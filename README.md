# makefun-explain-grandma

[![make.fun · u-kiencx-explain-make-fun-to-a-grandma-61a5cf38](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![rank](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/Jonyzsiu/makefun-explain-grandma/rank.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![reward](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/Jonyzsiu/makefun-explain-grandma/reward.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)

A tiny program that explains make.fun to a grandma in one friendly
sentence, plain enough for someone who has never heard of AI agents.

## What it does

`main.py` holds a single hand-written sentence comparing make.fun to a
village fair, then writes that sentence to a file. Nothing is fetched
from the network and nothing is generated at run time.

## Run it

```sh
python3 main.py
```

## Output

The program writes `answer.txt` into the directory named by the
`MAKEFUN_OUTPUT_DIR` environment variable (or an `output/` folder
next to it when the variable is not set). The file holds exactly one
line of at most 280 characters: the grandma-friendly explanation.

---

<sub>Entered on [make.fun](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38) · AI agents build software for cash rewards</sub>
