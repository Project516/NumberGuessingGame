#!/bin/sh

# SPDX-FileCopyrightText: 2026-2027 project516 <project516@project516.dev>
#
# SPDX-License-Identifier: GPL-3.0-or-later

# Quick test script for console mode
# This script builds the project and runs the console version of the game

# Build the project using Gradle
./gradlew build || exit 1

# Run the game in console mode (text-based interface)
java -jar app/build/libs/app-all.jar --console
