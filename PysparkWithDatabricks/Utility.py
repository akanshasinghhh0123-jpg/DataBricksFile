#!/usr/bin/env python3
"""Utility helpers for Spark session creation."""

import os
from pathlib import Path

JAVA_21_PATH = Path("/usr/local/sdkman/candidates/java/21.0.10-ms")


def resolve_java_home(candidate_paths):
    """Return the first Java installation that looks compatible with Spark."""
    for path in candidate_paths:
        java_bin = Path(path) / "bin" / "java"
        if java_bin.exists():
            return str(Path(path))
    return None


def configure_java_environment():
    """Force a compatible Java runtime before Spark starts."""
    java_home = None

    if JAVA_21_PATH.exists():
        java_home = str(JAVA_21_PATH)
    else:
        java_home = resolve_java_home(
            [
                Path(os.environ.get("JAVA_HOME", "")) if os.environ.get("JAVA_HOME") else None,
                Path("/usr/local/sdkman/candidates/java/current"),
                Path("/usr/lib/jvm/default-java"),
            ]
        )

    if java_home:
        os.environ["JAVA_HOME"] = java_home
        os.environ["PATH"] = f"{Path(java_home) / 'bin'}:{os.environ.get('PATH', '')}"

    return java_home


configure_java_environment()

from pyspark.sql import SparkSession


def build_spark_session(app_name="JSONLoader"):
    """Create a Spark session using a Java runtime that works in this environment."""
    builder = SparkSession.builder.master("local[*]").appName(app_name)
    builder = builder.config("spark.driver.memory", "2g")
    return builder.getOrCreate()
