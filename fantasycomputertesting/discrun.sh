#!/bin/bash
rundisc() {
    cat "/Users/MALATEYOURWAFFLES/testing/fantasycomputertesting/discs/$1" > "/Users/MALATEYOURWAFFLES/testing/fantasycomputertesting/SCALEdata.txt"
    python3 /Users/MALATEYOURWAFFLES/testing/fantasycomputertesting/SCALE_interpreter.py
}