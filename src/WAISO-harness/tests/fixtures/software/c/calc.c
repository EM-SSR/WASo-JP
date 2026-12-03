/* 網羅率の検査の試験に使う。safe_div の b == 0 の枝と、a < 0 && b < 0 の条件の組を、試験が通らない。 */
int add(int a, int b) { return a + b; }

int safe_div(int a, int b) {
    if (b == 0 || (a < 0 && b < 0)) {
        return 0;
    }
    return a / b;
}
