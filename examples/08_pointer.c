#include <stdio.h>

struct fnc {
    int *(*fn)(int *);
};

static int *next_element(int *p) {
    return p + 1;
}

int main(void) {
    int n[] = {16, 32};
    struct fnc mine = { .fn = next_element };
    int value = *mine.fn(n);
    printf("%x\n", (unsigned int)value);
    return 0;
}
