Greenland has lost ice every year since 1998, on best estimates, about 5,300 billion tonnes in all. That is enough to raise the world's seas by about 15 millimetres. The newest full year is 2025, when it lost about 120 billion tonnes.

## What stands out

- **The last clear gain was in 1996.** Greenland added about 140 billion tonnes. The small gain shown for 1997 is far less than its error, so call that year level.
- **2019 and 2012 were the worst years since 1986, when the modern record starts.** Each lost between 420 and 430 billion tonnes, too close to rank.
- **The 2010s were the worst decade since 1840,** on the best estimates. Losses averaged about 250 billion tonnes a year, against 60 billion in the 1990s and 160 billion so far in the 2020s.
- **Melt drove most of the rise.** Greenland lost about 140 billion tonnes a year more in 1998 to 2025 than in 1986 to 1997. About 70% of that came from the surface, where the authors put the change down to more meltwater, and nearly all the rest from icebergs and melting at the coast.

## Data

`data/greenland-ice-loss.csv` has one row per year from 1840, in billion tonnes, with an error beside every figure. In `change_gt` a gain is positive and a loss negative. The two loss columns are positive: change = surface - coast - base. The surface is snowfall minus melt, the coast is icebergs plus melting where glaciers meet the sea, and the base is melting under the ice, from the ground's heat, friction and meltwater.

[Ice Sheet Mass](https://datahub.io/core/ice-sheet-mass) weighs Greenland and Antarctica month by month from 2002, through their pull on satellites. This record adds up snow coming in and ice and water going out, so it goes back further and shows why the ice is changing. From January 2003 to the end of 2025 satellites give 4,600 billion tonnes lost and this record 4,800 billion. The real gap is probably wider, because the satellite figure also takes in Greenland's separate glaciers. Single years differ more, by 140 billion in 2016.

## Caveats

- **Years before 1986 are reconstructed** from weather records and ice cores. Later years combine three weather models with satellite measurements at the coast. Their errors average about 145 billion tonnes either way, often more than the change itself. The biggest loss in the file, 515 billion tonnes in 1931, is one of these. The 2021 paper names 2012 as the lowest year, because it smoothed the older ones.
- **The total since 1998 is uncertain.** The error is about 530 billion tonnes if each year's is independent. The authors warn that the coast error is probably the same every year, which would make it about 1,800 billion. In sea level that is 13 to 16 millimetres, or 10 to 20.
- **Six years since 1998 lost less than their error:** 1999, 2000, 2001, 2017, 2018 and 2022.
- **The surface error is too small in heavy-melt years from 1986.** It is a share of the net figure, which shrinks when snowfall and melt nearly cancel.
- **Only the main ice sheet is counted.** Greenland's separate glaciers and ice caps are left out, though satellites can't fully tell them apart.

## Source and licence

Geological Survey of Denmark and Greenland (GEUS): PROMICE mass balance product ([Larsen et al., 2026](https://doi.org/10.22008/FK2/OHI23Z); [Mankoff et al., 2021](https://doi.org/10.5194/essd-13-5001-2021)), CC BY 4.0. Changed by DataHub: columns renamed, figures rounded, method column added, separate models left out. Sea level uses the paper's 361.8 billion tonnes to the millimetre.

## Upkeep

Updated monthly: a job checks GEUS's file, which is recalculated daily, so past years can be revised. A year is added once all its models have caught up; 2026 should appear during 2027.
