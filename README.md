# piwoshell

A tiny shell, written in Python 3. No dependencies, no config files,
no ambition beyond being a pleasant place to type commands.

It is not bash. It is a shell that knows what it is.

## Run it

```sh
python3 piwoshell.py
```

You'll get a prompt:

```
piwo> 
```

Type `help` for the builtins, `exit` (or Ctrl-D) to leave.
Ctrl-C just gives you a fresh prompt — it won't kick you out.

## Builtins

| command | what it does |
|---|---|
| `help` | show this list |
| `exit`, `quit` | leave the shell |
| `cd [dir]` | change directory — no argument goes home |
| `pwd` | print the working directory |
| `echo [args]` | print its arguments (`$HOME` and `$USER` are expanded) |
| `clear` | clear the screen |
| `history` | show the commands from this session |
| `parakeet` | draw a parakeet. It is very good at its job. |
| `train` | draw a steam train. Choo choo. |

## Everything else

Anything that isn't a builtin is run as an external command, with
arguments, exactly as typed:

```
piwo> ls -la
piwo> python3 --version
```

If a command exits non-zero, piwoshell says so plainly:

```
piwo> false
[exit 1]
```

If the command doesn't exist, it says that too, instead of crashing.

## Notes

- Single file, standard library only. Copy `piwoshell.py` anywhere and run it.
- `history` is per-session only — when you exit, it's gone, like a good secret.
- The parakeet and the train were drawn by hand, in this repo, for this shell. They are not going anywhere.
