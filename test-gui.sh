#!/bin/sh

# SPDX-FileCopyrightText: 2026-2027 project516 <project516@project516.dev>
#
# SPDX-License-Identifier: GPL-3.0-or-later

# Quick test script for GUI mode
# This script builds the project and runs the graphical version of the game

# Build the project using Gradle
./gradlew build || exit 1

# Run the game in GUI mode (default - opens a window)
java -jar app/build/libs/app-all.jar
