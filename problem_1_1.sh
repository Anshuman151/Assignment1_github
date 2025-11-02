#! /bin/bash

# Command for 1a
curl -O https://schlieplab.org/Static/Teaching/DIT852/private-healthcare-percent-gdp.csv

# Command for 1b
sed "1,4d" private-healthcare-percent-gdp.csv | sed "2d" >> new_private-healthcare-percent-gdp.csv

# Command for 1c
sed "1d" new_private-healthcare-percent-gdp.csv | awk -F ',' '{print $1}' | uniq | wc -l


# Command for 1d
sed "1d" new_private-healthcare-percent-gdp.csv | awk -F, 'BEGIN{OFS=","} {printf "%s", $1; for (i=48; i<=58; i++) printf "%s%s", OFS, $i; print ""}' >> new_more-private-healthcare-percent-gdp.csv

# Command for 1e
sed "1d" new_private-healthcare-percent-gdp.csv | sort -t ',' -k48,48nr | awk -F ',' '{print $1}'


# Command for 1f
sed "1d" new_private-healthcare-percent-gdp.csv | sort -t ',' -k48,48nr | awk -F ',' '{print $1}'

