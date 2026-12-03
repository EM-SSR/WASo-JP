//! 試験の結果、診断、証明の検査の試験に使う。test_div_fails は失敗し、needless_return は clippy の指摘になる。
//! Kani のハーネス add_never_overflows は、i32 の加算のオーバーフローで失敗する。

pub fn add(a: i32, b: i32) -> i32 {
    return a + b;
}

pub fn safe_div(a: i32, b: i32) -> i32 {
    if b == 0 {
        0
    } else {
        a / b
    }
}

#[cfg(kani)]
mod proofs {
    #[kani::proof]
    fn add_never_overflows() {
        let a: i32 = kani::any();
        let b: i32 = kani::any();
        super::add(a, b);
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_add() {
        assert_eq!(add(2, 3), 5);
    }

    #[test]
    fn test_div_fails() {
        assert_eq!(safe_div(6, 0), 3);
    }
}
