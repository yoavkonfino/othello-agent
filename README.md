# Othello agents: with and without neural networks

A final project for the AI specialization. I build agents that play 6×6 Othello
and learn by playing against themselves, and I compare three ways to build them:

1. **Agent 1:** no neural network. An n-tuple (pattern) evaluation trained by
   TD learning from self-play, used with alpha-beta search.
2. **Agent 2:** the same agent, with a small neural network as the evaluation
   instead of the n-tuple tables.
3. **Agent 3:** a neural network from the start. An AlphaZero-style agent with
   a policy and a value, MCTS and self-play.

If time remains, I also compare a CNN with a CNN plus attention inside agent 3.

## Folders

- `engine/`: the Othello game (board, legal moves, flipping discs, game end)
- `agents/`: the players (random, greedy, weighted squares, and the three agents)
- `tests/`: tests for the game and the agents

## Status

- [ ] Game engine
- [ ] Baseline players and the match script
- [ ] Alpha-beta search
- [ ] Plain MCTS
- [ ] Agent 1
- [ ] Agent 2
- [ ] Agent 3
- [ ] Website (Flask)

## Sources

- AlphaZero: https://arxiv.org/abs/1712.01815
- Surag Nair, a simple AlphaZero explanation: https://suragnair.github.io/posts/alphazero.html
- N-tuple networks for Othello (Jaśkowski): https://arxiv.org/abs/1406.1509
- Logistello (M. Buro): https://webdocs.cs.ualberta.ca/~mburo/log.html
