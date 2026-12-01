# Copyright (c) 2026 Contributors to COVESA
#
# This program and the accompanying materials are made available under the
# terms of the Mozilla Public License 2.0 which is available at
# https://www.mozilla.org/en-US/MPL/2.0/
#
# SPDX-License-Identifier: MPL-2.0

import subprocess
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent

LONG_KEY = (
    "A.AnExtremelyLongBranchNameNumberOne.AnExtremelyLongBranchNameNumberTwo."
    "AnExtremelyLongBranchNameNumberThree.AnExtremelyLongSignalName"
)


def test_long_keys_use_plain_syntax(tmp_path):
    vspec = HERE / "test.vspec"
    output = tmp_path / "out.yaml"
    cmd = f"vspec export yaml --vspec {vspec} --output {output}"
    subprocess.run(cmd.split(), check=True)

    # PyYAML switches to the explicit "? key" syntax for keys of about 123 characters or more
    assert len(LONG_KEY) >= 128
    text = output.read_text(encoding="utf-8")
    assert not any(line.startswith(("? ", ": ")) for line in text.splitlines())
    assert f"\n{LONG_KEY}:\n" in text

    with open(output, encoding="utf-8") as f:
        content = yaml.safe_load(f)
    assert content[LONG_KEY]["datatype"] == "int8"
