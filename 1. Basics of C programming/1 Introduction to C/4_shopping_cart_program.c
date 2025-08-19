#include <stdio.h>
#include <string.h>

int main() {

    // Shopping cart program

    char item[50] = "";
    float price = 0.0f;
    int qauntity = 0;
    char currency = '$';
    float total = 0.0f;

    printf("What item would you like to buy?: ");
    fgets(item, sizeof(item), stdin);
    item[strlen(item) - 1] = '\0';

    printf("What is the price for each item?: ");
    scanf("%f", &price);

    printf("How many would you like?: ");
    scanf("%d", &qauntity);

    total = price * qauntity;

    printf("\nYou have bought %d %s\n", qauntity, item);

    printf("The total is: %c%.2f", currency, total);
}
