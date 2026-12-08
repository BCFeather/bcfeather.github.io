#!/usr/bin/env python3
import sys
sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
from batch import run

POSTS = [
{
"slug": "a-court-ruling-makes-social-insurance-mandatory-for-every-worker",
"title": "A court ruling makes social insurance mandatory for every worker",
"date": "2025-09-01T23:30:00+08:00",
"cat": "economy",
"description": "A judicial interpretation effective on 1 September voids any agreement between an employer and a worker to skip pension and medical contributions, and the cost falls on the small firms that had relied on them.",
"body": """A judicial interpretation from the Supreme People's Court took effect on 1 September and it makes the payment of social insurance a legal obligation that no contract can set aside. Employers and workers who had agreed to skip the contributions now face a rule that voids the agreement and allows the worker to claim compensation.

The practice the ruling targets is common. A worker who waives the pension and medical contributions takes home more each month, and the employer saves about 30 per cent of payroll, and both parties have signed such arrangements in small firms and in the platform economy for a decade.

The cost of compliance is the reason the practice spread. Contributions for pension, medical, unemployment injury and maternity insurance come to about 40 per cent of a wage in the large cities, of which the employer pays the larger share, and a restaurant with 10 staff faces an increase of 60,000 yuan a year.

The ruling's enforcement is the question that employers have asked. The interpretation binds the courts in disputes that come before them, and it does not create an inspectorate, which means that a worker has to bring a claim for the rule to bite.

The platform economy is the sector that the ruling reaches furthest into. Delivery riders and drivers have been classified as independent contractors by most platforms, and the interpretation does not change that classification, although it does make the platforms' subcontractors liable for the contributions of the workers they supply.

The economics of the change are disputed. Analysts who follow the pension fund put the revenue gain at 1 to 2 per cent of contributions, and the firms that employ low-wage labour say the cost will be passed on through prices or through fewer hires."""
},
]
run(POSTS)
