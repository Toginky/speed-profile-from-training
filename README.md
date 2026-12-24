# Speed profile from training

**Shows whether a player needs acceleration or top speed, without giving up a session to test it.**

![Two players' speed profiles against the squad average](profile.png)

## What it helps staff decide

- **What to train.** Player 01 is behind the squad off the mark. Player 02 is quick early and runs out of top speed. They need different work.
- **Whether it's working.** Run it again after a block and compare the lines.
- **Who to leave out for now.** A player with too few sessions gets no profile, so nobody acts on a guess.

## How it works

1. Takes every speed and acceleration a player hit in normal training.
2. Keeps the best two efforts at each speed.
3. Fits a straight line. One end is max acceleration, the other is max speed.
4. Rejects the profile if there are under six sessions or the fit is poor.

The idea of a profile from training data follows Morin et al. (2021). The cut-offs here are my own choices for the demo.

## Run it

```
pip install -r requirements.txt
python demo.py
python -m pytest
```

The same fit in R: `Rscript profile.R`

## Data

Every player and number here is made up by the code in this repo.

More projects: [live portfolio](https://toginky.github.io/sports-science-portfolio/)

<sub>Directed by Kit, built with AI coding tools.</sub>
