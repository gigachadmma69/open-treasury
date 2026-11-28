#!/bin/sh
case "$1" in
  *sername*) cat /home/sandbox/.vault/github-token-open-treasury-a553dd/username ;;
  *) cat /home/sandbox/.vault/github-token-open-treasury-a553dd/password ;;
esac
