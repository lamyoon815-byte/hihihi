#include <stdio.h>

int main(void)
{
double totalcollections, sales, countrytax, statetax, totaltax ;
int month;
totalcollections=0;

while ((totalcollections!=-1)) {

printf ("Enter total amount collected (-1 to quit)");
scanf("%lf", &totalcollections);


if (totalcollections ==-1) {
printf("End the program");
break;}

printf("Enter the month");
scanf("%d", &month);

sales = totalcollections / 1.09; 
countrytax = sales * 0.05;            
statetax = sales * 0.04;            
totaltax = countrytax + statetax; 


printf("Total Collection: $%.2f\n", totalcollections);
printf("Sales: $%.2f\n", sales);
printf("Country Sales Tax: $%.2f\n", countrytax);
printf("Total Sales Tax Collected: $%.2f\n", totaltax);
}
}


