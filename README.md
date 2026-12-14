# fare-act-rents
DiD study on whether a ban of tenant-paid brokers' fees (FARE Act) raised rents in NYC


# Background:
New York City's Fairness in Apartment Rental Expenses (FARE) Act took effect in
June 11, 2025. The main effect this project will look at concerns the prohibition
of tenants being charged broker fees for brokers that represent the landlords.


# Research Question: 
Did the FARE Act raise rents by the full amount of the broker fee,
and if not, how much of it was passed on?


## Hypothesis

Full pass-through = the broker fee spread over a 12-month lease, about 6% across
all NYC rentals.

**Test 1: Was the full fee passed into rent?**
- H0: NYC asking rents rose by the full fee relative to the Westchester control
  (DiD coefficient on NYC x Post = 6%).
- H1: NYC asking rents rose by a different amount than the full fee
  (coefficient ≠ 6%).

**Test 2: Was any of the fee passed into rent?**
- H0: NYC asking rents did not change relative to the control (coefficient = 0).
- H1: NYC asking rents changed relative to the control (coefficient ≠ 0).

**Expectation:** partial pass-through, between 0 and 6%, more likely closer to 0
based on previous studies using different methodologies.


# Dataset
Rentals → ZORI (Smoothed, Seasonally Adjusted): All Homes Plus Multifamily → ZIP Code

