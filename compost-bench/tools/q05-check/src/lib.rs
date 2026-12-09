#![forbid(unsafe_code)]
//! Q-05 PyADM1 numerical checks. This does NOT score the frozen Q-05 band
//! (that stays in `src/adm1_q05_band.py`). It only checks that a PyADM1 run is
//! numerically trustworthy before it is scored:
//!
//! 1. Convergence: every scored metric changes by at most `CONV_REL` (relative;
//!    pH absolute) when the solve_ivp tolerances are refined 100x.
//! 2. Gas-phase CH4 balance: at the final (steady) state the methane leaving in
//!    the gas, `q_gas_headspace * S_gas_ch4`, equals the liquid-to-gas transfer
//!    `k_L_a (S_ch4 - 64 K_H_ch4 p_gas_ch4) V_liq` within `BAL_REL`.
//!
//! Neither threshold uses the qsdsan reference values.

pub mod json;

use json::Value;
use std::collections::BTreeMap;

pub const CONV_REL: f64 = 1e-4;
pub const CONV_PH_ABS: f64 = 1e-4;
pub const BAL_REL: f64 = 1e-3;
pub const METRICS: [&str; 4] = ["S_ac_eff_mg_L", "S_ch4_eff_mg_L", "pH", "CH4_kgCOD_d"];

#[derive(Debug, Clone, PartialEq)]
pub struct PointCheck {
    pub key: String,
    pub conv_worst: f64,
    pub conv_metric: String,
    pub balance_rel: f64,
    pub pass: bool,
    pub notes: Vec<String>,
}

pub fn load_rows(text: &str) -> Result<BTreeMap<String, Value>, String> {
    let mut out = BTreeMap::new();
    for (n, line) in text.lines().enumerate() {
        if line.trim().is_empty() {
            continue;
        }
        let v = json::parse(line).map_err(|e| format!("line {}: {e}", n + 1))?;
        if v.get("status").and_then(Value::as_str) != Some("ok") {
            continue;
        }
        if let Some(k) = v.get("key").and_then(Value::as_str) {
            // Last ok row for a key wins, as in run_q05 resume.
            out.insert(k.to_string(), v);
        }
    }
    Ok(out)
}

fn num(v: &Value, k: &str) -> Option<f64> {
    v.get(k).and_then(Value::as_f64).filter(|x| x.is_finite())
}

pub fn rel(a: f64, b: f64) -> f64 {
    if b == 0.0 {
        (a - b).abs()
    } else {
        (a - b).abs() / b.abs()
    }
}

pub fn check_point(key: &str, primary: Option<&Value>, refined: Option<&Value>) -> PointCheck {
    let mut c = PointCheck {
        key: key.to_string(),
        conv_worst: f64::NAN,
        conv_metric: String::new(),
        balance_rel: f64::NAN,
        pass: false,
        notes: Vec::new(),
    };
    let (Some(p), Some(r)) = (primary, refined) else {
        c.notes.push("missing primary or refined ok row".into());
        return c;
    };
    let mut ok = true;
    let mut worst = 0.0f64;
    for m in METRICS {
        let (Some(a), Some(b)) = (num(p, m), num(r, m)) else {
            c.notes.push(format!("{m} missing or non-finite"));
            ok = false;
            continue;
        };
        let (d, lim) = if m == "pH" {
            ((a - b).abs(), CONV_PH_ABS)
        } else {
            (rel(a, b), CONV_REL)
        };
        // Normalise so worst is comparable across metric kinds.
        let score = d / lim;
        if score > worst || c.conv_metric.is_empty() {
            worst = worst.max(score);
            c.conv_worst = d;
            c.conv_metric = m.to_string();
        }
        if d > lim {
            ok = false;
            c.notes
                .push(format!("{m} not converged: {a} vs refined {b}"));
        }
    }
    match (num(p, "CH4_kgCOD_d"), num(p, "_ch4_transfer_kgCOD_d")) {
        (Some(out), Some(tr)) => {
            c.balance_rel = rel(out, tr);
            if c.balance_rel > BAL_REL {
                ok = false;
                c.notes
                    .push(format!("gas CH4 balance open: out {out} vs transfer {tr}"));
            }
        }
        _ => {
            ok = false;
            c.notes.push("CH4 balance fields missing".into());
        }
    }
    c.pass = ok;
    c
}

pub fn check_all(
    primary: &BTreeMap<String, Value>,
    refined: &BTreeMap<String, Value>,
    keys: &[String],
) -> Vec<PointCheck> {
    keys.iter()
        .map(|k| check_point(k, primary.get(k), refined.get(k)))
        .collect()
}

#[cfg(test)]
mod tests {
    use super::*;

    fn row(ch4: f64, tr: f64, sac: f64) -> Value {
        json::parse(&format!(
            r#"{{"key":"k","status":"ok","S_ac_eff_mg_L":{sac},"S_ch4_eff_mg_L":41.3566,"pH":6.7458,"CH4_kgCOD_d":{ch4},"_ch4_transfer_kgCOD_d":{tr}}}"#
        ))
        .unwrap()
    }

    // Known numbers from the 28 Nov 2026 brewery centre diagnostic.
    #[test]
    fn scipy_default_run_fails_balance() {
        let p = row(892.8850717225141, 969.9272873402625, 41.608);
        let r = row(966.7719489681804, 966.7750126798028, 41.6136);
        let c = check_point("k", Some(&p), Some(&r));
        assert!(!c.pass);
        assert!(c.balance_rel > 0.07);
    }

    #[test]
    fn converged_run_passes() {
        let p = row(966.772087695582, 966.7750067415795, 41.61355923607453);
        let r = row(966.7719489681804, 966.7750126798028, 41.61355925190438);
        let c = check_point("k", Some(&p), Some(&r));
        assert!(c.pass, "{c:?}");
        assert!(c.balance_rel < 1e-5);
    }

    #[test]
    fn missing_refined_fails() {
        let p = row(1.0, 1.0, 1.0);
        assert!(!check_point("k", Some(&p), None).pass);
    }

    #[test]
    fn nonfinite_fails() {
        let p = json::parse(r#"{"key":"k","status":"ok","S_ac_eff_mg_L":NaN,"S_ch4_eff_mg_L":1,"pH":7,"CH4_kgCOD_d":1,"_ch4_transfer_kgCOD_d":1}"#).unwrap();
        let r = row(1.0, 1.0, 1.0);
        assert!(!check_point("k", Some(&p), Some(&r)).pass);
    }

    #[test]
    fn rel_zero_reference_is_absolute() {
        assert_eq!(rel(1e-9, 0.0), 1e-9);
        assert!((rel(105.0, 100.0) - 0.05).abs() < 1e-15);
    }

    #[test]
    fn load_rows_skips_failed_and_keeps_last_ok() {
        let t = "{\"key\":\"a\",\"status\":\"failed\"}\n{\"key\":\"a\",\"status\":\"ok\",\"x\":1}\n\n{\"key\":\"a\",\"status\":\"ok\",\"x\":2}\n";
        let m = load_rows(t).unwrap();
        assert_eq!(m["a"].get("x").unwrap().as_f64(), Some(2.0));
    }
}
