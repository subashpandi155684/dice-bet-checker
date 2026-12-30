# Dice Bet Checker

*Because "I have a good feeling about this" is not a strategy.*

## What question does it answer?

For a given payout on rolling a total of 7 with two dice, is the bet worth taking? This program delivers one of three verdicts. Take the bet, skip it, or call it fair. You risk ₹1 on every roll.

It presents two results side by side.

- **Maths says** is the expected value (EV), the average we *should* receive per roll according to pure mathematics.
- **Simulation says** is what *actually* happened when the computer rolled the dice, as many times as you asked.

The verdict depends only on the payout. The dice may have their moods, but the mathematics does not.

## How is EV calculated?

Two dice have 36 possible outcomes. Of these, 6 add up to 7 and the remaining 30 do not.

EV = (6 × payout − 30 × 1) / 36

We multiply the winning outcomes by the amount gained, subtract the losing outcomes multiplied by the ₹1 lost, and divide by the total number of outcomes.

## What did I observe?

As the number of trials increases, the simulation result gets closer and closer to the expected value. This is known as the law of large numbers. In short, luck can shout for a few rolls, but mathematics usually gets the last word.
