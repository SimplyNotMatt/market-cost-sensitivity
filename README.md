# Market Cost Sensitivity

How much do transaction costs change the result of the same set of trades?

I'm building a small Python script that takes a fixed list of hypothetical
trades and compares gross and net results at 0, 5 and 10 basis points per
side. The first version will use synthetic data so I can check the
calculations by hand.

## First version

- Create a CSV of five hypothetical trades.
- Calculate the cost of entering and exiting each trade.
- Compare results across the three cost assumptions.
- Add a command to run the script and show the output here.
