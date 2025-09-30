#!/bin/zsh
alias manage.py='docker-compose run --rm api python manage.py'

# Run tests, trail arguments at the end
manage.py test --keepdb --failfast -v 2 $@