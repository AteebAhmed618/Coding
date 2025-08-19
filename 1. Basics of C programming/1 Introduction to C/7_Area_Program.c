#include <stdio.h>
#include <math.h>

int main() {

    double radius = 0.0;
    double area = 0.0;
    const double PI = 3.14159;
    double SA = 0.0;
    double volume = 0.0; 

    printf("Enter the radius: ");
    scanf("%lf", &radius);

    area = PI * pow(radius, 2);
    SA = 4 * PI * pow(radius, 2);
    volume = (4.0 / 3.0) * PI * pow(radius, 2);

    printf("The area is: %.2lf\n", area);
    printf("The surface area is: %.2lf\n", SA);
    printf("The volume is: %.2lf\n", volume);

    return 0;
}
