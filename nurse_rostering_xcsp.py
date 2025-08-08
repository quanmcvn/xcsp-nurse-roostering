import pycsp3

nurses, weeks = (pycsp3.data.nurses, pycsp3.data.weeks) or (30, 12)
print(nurses, weeks)
days = weeks * 7

DAY, EVENING, NIGHT, OFF = shifts = range(4)

x = pycsp3.VarArray(size=[nurses, days], dom=shifts)

pycsp3.satisfy(
	(pycsp3.Count(within=x[nurse][day:day+7], value=OFF) <= 1 for nurse in range(nurses) for day in range(0, days - 7)),
	(pycsp3.Count(within=x[nurse][day:day+14], value=OFF) <= 4 for nurse in range(nurses) for day in range(0, days - 14)),
	
	(pycsp3.Count(within=x[nurse][day:day+14], value=EVENING) >= 4 for nurse in range(nurses) for day in range(0, days - 14)),
	(pycsp3.Count(within=x[nurse][day:day+14], value=EVENING) <= 8 for nurse in range(nurses) for day in range(0, days - 14)),
	
	(pycsp3.Count(within=x[nurse][day:day+28], value=OFF) <= 8 for nurse in range(nurses) for day in range(0, days - 28)),
	
	(pycsp3.Count(within=x[nurse][day:day+14], value=NIGHT) >= 1 for nurse in range(nurses) for day in range(0, days - 14)),
	(pycsp3.Count(within=x[nurse][day:day+14], value=NIGHT) <= 4 for nurse in range(nurses) for day in range(0, days - 14)),
	
	(pycsp3.Count(within=x[nurse][day:day+7], value=EVENING) >= 2 for nurse in range(nurses) for day in range(0, days - 7)),
	(pycsp3.Count(within=x[nurse][day:day+7], value=EVENING) <= 4 for nurse in range(nurses) for day in range(0, days - 7)),

	(pycsp3.Count(within=x[nurse][day:day+2], value=NIGHT) <= 1 for nurse in range(nurses) for day in range(0, days - 2)),

)