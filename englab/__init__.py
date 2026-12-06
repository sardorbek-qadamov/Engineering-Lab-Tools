"""General-purpose educational laboratory analysis tools."""
import math
import statistics

__version__ = '0.1.0'


def _values(values, minimum=1):
    data = [float(x) for x in values]
    if len(data) < minimum or not all(math.isfinite(x) for x in data):
        raise ValueError(f'Expected at least {minimum} finite measurements')
    return data


def summarize(values):
    """Sample statistics; standard uncertainty is Type A only."""
    data = _values(values, 2)
    sd = statistics.stdev(data)
    return dict(count=len(data), mean=statistics.mean(data), minimum=min(data),
                maximum=max(data), sample_sd=sd, type_a_uncertainty=sd/math.sqrt(len(data)))


def calibrate(reference, indicated):
    """OLS fit: indicated = slope * reference + intercept."""
    x, y = _values(reference, 3), _values(indicated, 3)
    if len(x) != len(y):
        raise ValueError('Calibration columns must be equal in length')
    xm, ym = statistics.mean(x), statistics.mean(y)
    sxx = sum((v-xm)**2 for v in x)
    if sxx == 0:
        raise ValueError('Reference measurements must vary')
    slope = sum((a-xm)*(b-ym) for a,b in zip(x,y))/sxx
    intercept = ym-slope*xm
    residual = sum((b-(slope*a+intercept))**2 for a,b in zip(x,y))
    total = sum((b-ym)**2 for b in y)
    return dict(count=len(x), slope=slope, intercept=intercept,
                residual_sd=math.sqrt(residual/(len(x)-2)),
                r_squared=1-residual/total if total else None)


def inspect_dimensions(values, nominal, tolerance):
    """Symmetric inclusive tolerance check; not a guard-band decision rule."""
    data = _values(values)
    nominal, tolerance = _values([nominal,tolerance],2)
    if tolerance < 0:
        raise ValueError('Tolerance must be nonnegative')
    lower, upper = nominal-tolerance, nominal+tolerance
    passed = sum(lower <= value <= upper for value in data)
    return dict(count=len(data), lower=lower, upper=upper, passed=passed,
                failed=len(data)-passed, pass_percent=100*passed/len(data))


def print_cost(grams, price_per_kg, hours, watts, electricity_price):
    """Material and energy estimate; all prices in one chosen currency."""
    grams, price_per_kg, hours, watts, electricity_price = _values(
        [grams,price_per_kg,hours,watts,electricity_price],5)
    if min(grams,price_per_kg,hours,watts,electricity_price) < 0:
        raise ValueError('Cost inputs must be nonnegative')
    material = grams/1000*price_per_kg
    kwh = hours*watts/1000
    energy = kwh*electricity_price
    return dict(material=material, energy_kwh=kwh, electricity=energy, total=material+energy)
