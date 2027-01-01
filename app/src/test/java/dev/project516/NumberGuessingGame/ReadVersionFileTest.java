// SPDX-FileCopyrightText: 2026-2027 project516 <project516@project516.dev>
//
// SPDX-License-Identifier: GPL-3.0-or-later

package dev.project516.NumberGuessingGame;

import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.Test;

class ReadVersionFileTest {
    @Test
    void readVersionReturnsNonEmptyString() {
        ReadVersionFile versionFile = new ReadVersionFile();
        String version = versionFile.readVersion();
        assertNotNull(version, "Version should not be null");
        assertFalse(version.isEmpty(), "Version should not be empty");
    }
}
