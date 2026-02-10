#!/bin/bash
JMETER_HOME=${JMETER_HOME:-./jmeter}

mkdir -p results/html

$JMETER_HOME/bin/jmeter -n   -t tests/api_test.jmx   -l results/results.jtl   -e -o results/html

echo "HTML report generated in results/html"
