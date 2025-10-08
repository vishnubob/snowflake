#!/usr/bin/env python

from __future__ import absolute_import
import aws
import sys

ss = aws.SnowflakeServices()
job = aws.SnowflakeJob(sys.argv[1])
ss.send_work(job)
