# BudgetDSL

A tiny declarative domain-specific language for monthly budgets, built for
Syntax Summit (Devpost). Instead of spreadsheet formulas, you describe your
money in plain statements and the interpreter answers: how much is left,
where it goes, and how long each savings goal takes.

## Syntax

```
income  <name> <amount>
expense <name> <amount> [category]
goal    <name> <amount>
print   summary | expenses | goals
```

- Amounts accept a `k` suffix (`500k` = 500,000), commas and underscores.
- Comments start with `#`. Blank lines are ignored.
- Errors are reported with the source line number.

## Example

`examples/monthly.budget`:

```
income salary 5000k
income freelance 750k
expense rent 1500k housing
expense food 1200k living
expense transport 400k living
expense internet 300k bills
goal emergency_fund 10000k
goal laptop 8000k
print summary
print expenses
print goals
```

Output:

```
Income: 5,750,000
Expenses: 3,400,000
Remaining: 2,350,000
Savings rate: 40.9%
rent [housing]: 1,500,000
food [living]: 1,200,000
transport [living]: 400,000
internet [bills]: 300,000
Goal emergency_fund: 10,000,000 -> 4.3 months at current surplus
Goal laptop: 8,000,000 -> 3.4 months at current surplus
```

## Run

```bash
python3 budget.py examples/monthly.budget
python3 test_budget.py   # 3/3 tests
```

No dependencies; Python 3 standard library only.

## Design

Four statements cover the whole domain: money in, money out (with an
optional category), savings targets, and three built-in reports. The
interpreter is a single pass over the source, so `print` reflects exactly
the statements above it — budgets read top to bottom like a story.

## License

MIT
