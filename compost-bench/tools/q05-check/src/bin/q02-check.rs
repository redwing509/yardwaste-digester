#![forbid(unsafe_code)]
//! Usage: q02-check PRIMARY/pyadm1_predictions.json REFINED/pyadm1_predictions.json
//! Exit 0 only if convergence and gas-balance checks pass.
use q05_check::{check_flat, json, BAL_REL, CONV_REL};
use std::process::ExitCode;

fn main() -> ExitCode {
    let args: Vec<String> = std::env::args().skip(1).collect();
    if args.len() != 2 {
        eprintln!("usage: q02-check PRIMARY.json REFINED.json");
        return ExitCode::from(2);
    }
    let read = |p: &str| {
        std::fs::read_to_string(p)
            .map_err(|e| format!("{p}: {e}"))
            .and_then(|t| json::parse(&t))
    };
    let (a, b) = match (read(&args[0]), read(&args[1])) {
        (Ok(a), Ok(b)) => (a, b),
        (Err(e), _) | (_, Err(e)) => {
            eprintln!("{e}");
            return ExitCode::from(2);
        }
    };
    let c = check_flat(&a, &b);
    println!("# limits: convergence rel {CONV_REL:e}; gas CH4 balance rel {BAL_REL:e}");
    println!("worst convergence\t{:.3e}\t{}", c.conv_worst, c.conv_metric);
    println!("gas CH4 balance rel\t{:.3e}", c.balance_rel);
    for n in &c.notes {
        println!("note\t{n}");
    }
    println!("overall\t{}", if c.pass { "PASS" } else { "FAIL" });
    if c.pass {
        ExitCode::SUCCESS
    } else {
        ExitCode::from(1)
    }
}
