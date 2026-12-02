#!/usr/bin/env python3
"""piwoshell — a tiny shell, written in Python 3, no dependencies.

A small, honest shell: a prompt, a few builtins, and everything else
handed off to the system. It does not try to be bash. It tries to be
pleasant.
"""

import os
import shlex
import subprocess
import sys

PROMPT = "piwo> "
VERSION = "0.1.0"

PARAKEET = r"""
       __
      /  \__
     | o   \_>  chirp!
     |  ___  |
      \_/ \  |
         \ \ |
          \ \|
           \ |
            \|
           _/ \_
    ________/   \________
"""

TRAIN = r"""
            ___________
           | [] [] [] |   choo choo!
      ______|_________|______
     |  ___  ___  ___  ___  |
     | |   ||   ||   ||   | |
     | |___||___||___||___| |
     |_____________________|
        (o)   (o)   (o)  (o)
     =========================
"""

HELP_TEXT = """piwoshell {version} — a tiny shell.

builtins:
  help              show this help
  exit, quit        leave the shell
  cd [dir]          change directory (no arg goes home)
  pwd               print the working directory
  echo [args]       print args ($HOME and $USER are expanded)
  clear             clear the screen
  history           show commands from this session
  parakeet          draw a parakeet. it is very good at its job.
  train             draw a steam train

anything else is run as an external command, with arguments.
a non-zero exit code is reported plainly, like: [exit 1]
""".format(version=VERSION)


def expand(text):
    """Expand $HOME, $USER and ~ the way a shell-ish person would expect."""
    # $USER is often unset in non-login shells; fall back to the login name.
    if "$USER" in text and "USER" not in os.environ:
        try:
            import getpass
            text = text.replace("$USER", getpass.getuser())
        except Exception:
            pass
    return os.path.expandvars(os.path.expanduser(text))


def do_cd(args):
    target = args[0] if args else "~"
    try:
        os.chdir(expand(target))
    except FileNotFoundError:
        print("cd: no such directory: {0}".format(target))
    except NotADirectoryError:
        print("cd: not a directory: {0}".format(target))
    except PermissionError:
        print("cd: permission denied: {0}".format(target))
    except OSError as e:
        print("cd: {0}".format(e))


def do_echo(args):
    print(" ".join(expand(a) for a in args))


def run_external(argv):
    """Run an external command, report a non-zero exit plainly."""
    try:
        result = subprocess.run(argv)
    except FileNotFoundError:
        print("piwo: command not found: {0}".format(argv[0]))
        return 127
    except PermissionError:
        print("piwo: permission denied: {0}".format(argv[0]))
        return 126
    except OSError as e:
        print("piwo: {0}".format(e))
        return 1
    if result.returncode != 0:
        print("[exit {0}]".format(result.returncode))
    return result.returncode


def main():
    history = []
    print("piwoshell {0} — type 'help' for builtins, 'exit' to leave.".format(VERSION))
    while True:
        try:
            line = input(PROMPT)
        except EOFError:
            # Ctrl-D: say goodbye, don't traceback.
            print("\nbye!")
            break
        except KeyboardInterrupt:
            # Ctrl-C: drop the line, print a fresh prompt.
            print()
            continue

        stripped = line.strip()
        if not stripped:
            continue
        history.append(stripped)

        try:
            argv = shlex.split(line)
        except ValueError as e:
            print("piwo: {0}".format(e))
            continue
        if not argv:
            continue

        cmd, args = argv[0], argv[1:]

        if cmd in ("exit", "quit"):
            print("bye!")
            break
        elif cmd == "help":
            print(HELP_TEXT, end="")
        elif cmd == "cd":
            do_cd(args)
        elif cmd == "pwd":
            print(os.getcwd())
        elif cmd == "echo":
            do_echo(args)
        elif cmd == "clear":
            # ANSI clear, the boring reliable way.
            print("\033[H\033[J", end="")
        elif cmd == "history":
            for i, entry in enumerate(history, 1):
                print("{0:4d}  {1}".format(i, entry))
        elif cmd == "parakeet":
            print(PARAKEET)
        elif cmd == "train":
            print(TRAIN)
        else:
            run_external(argv)

    return 0


if __name__ == "__main__":
    sys.exit(main())
