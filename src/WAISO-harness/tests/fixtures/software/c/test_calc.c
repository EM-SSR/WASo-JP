#include <string.h>

int add(int a, int b);
int safe_div(int a, int b);

int main(int argc, char **argv) {
    if (argc > 1 && strcmp(argv[1], "add") == 0) return add(2, 3) == 5 ? 0 : 1;
    if (argc > 1 && strcmp(argv[1], "div") == 0) return safe_div(6, 3) == 2 ? 0 : 1;
    return 1;
}
