#![forbid(unsafe_code)]
//! Usage: q05-check PRIMARY/pyadm1_points.jsonl REFINED/pyadm1_points.jsonl [KEY...]
//! Exit 0 only if every key (default: every key in PRIMARY) passes.
use q05_check::{check_all, load_rows, BAL_REL, CONV_PH_ABS, CONV_REL};
use std::process::ExitCode;

fn main() -> ExitCode {
    let args: Vec<String> = std::env::args().skip(1).collect();
    if args.len() < 2 {
        eprintln!("usage: q05-check PRIMARY.jsonl REFINED.jsonl [KEY...]");
        return ExitCode::from(2);
    }
    let read = |p: &str| {
        std::fs::read_to_string(p)
            .map_err(|e| format!("{p}: {e}"))
            .and_then(|t| load_rows(&t))
    };
    let (primary, refined) = match (read(&args[0]), read(&args[1])) {
        (Ok(a), Ok(b)) => (a, b),
        (Err(e), _) | (_, Err(e)) => {
            eprintln!("{e}");
            return ExitCode::from(2);
        }
    };
    let keys: Vec<String> = if args.len() > 2 {
        args[2..].to_vec()
    } else {
        primary.keys().cloned().collect()
    };
    if keys.is_empty() {
        eprintln!("no ok rows");
        return ExitCode::from(1);
    }
    let checks = check_all(&primary, &refined, &keys);
    println!("# limits: convergence rel {CONV_REL:e} (pH abs {CONV_PH_ABS:e}); gas CH4 balance rel {BAL_REL:e}");
    println!("key\tconv_worst\tconv_metric\tbalance_rel\tresult");
    let mut all = true;
    for c in &checks {
        all &= c.pass;
        println!(
            "{}\t{:.3e}\t{}\t{:.3e}\t{}{}",
            c.key,
            c.conv_worst,
            c.conv_metric,
            c.balance_rel,
            if c.pass { "PASS" } else { "FAIL" },
            if c.notes.is_empty() {
                String::new()
            } else {
                format!("\t{}", c.notes.join("; "))
            }
        );
    }
    println!("overall\t{}", if all { "PASS" } else { "FAIL" });
    if all {
        ExitCode::SUCCESS
    } else {
        ExitCode::from(1)
    }
}
