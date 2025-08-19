#include <stdio.h>
#include <math.h>

int main() {

    // Compound Interest Calc

    double principal = 0.0;
    double rate = 0.0;
    int years = 0;
    int timescompound = 0;
    double total = 0.0;

    printf("Compound Interest Calc\n");

    printf("Enter the principal amount: ");
    scanf("%lf", &principal);

    printf("Enter the interest rate % (r): ");
    scanf("%lf", &rate);
    rate /= 100;

    printf("Enter the no. of years: ");
    scanf("%d", &years);

    printf("Enter the number of times compounded per year: ");
    scanf("%d", &timescompound);
    
    total = principal* pow(1 + rate / timescompound, timescompound * years);

    printf("After %d years, the total will be $%.2lf", years, total);

    return 0;

}
