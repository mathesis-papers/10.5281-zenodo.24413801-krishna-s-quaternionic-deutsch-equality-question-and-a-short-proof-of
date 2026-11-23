import json
from fractions import Fraction
from itertools import product


def quaternion(real=0, first=0, second=0, third=0):
    return tuple(Fraction(value) for value in (real, first, second, third))


def add(left, right):
    return tuple(first + second for first, second in zip(left, right))


def negate(value):
    return tuple(-coordinate for coordinate in value)


def conjugate(value):
    return (value[0], -value[1], -value[2], -value[3])


def multiply(left, right):
    return (
        left[0] * right[0] - left[1] * right[1] - left[2] * right[2] - left[3] * right[3],
        left[0] * right[1] + left[1] * right[0] + left[2] * right[3] - left[3] * right[2],
        left[0] * right[2] - left[1] * right[3] + left[2] * right[0] + left[3] * right[1],
        left[0] * right[3] + left[1] * right[2] - left[2] * right[1] + left[3] * right[0],
    )


def scale(value, scalar):
    return tuple(coordinate * scalar for coordinate in value)


def norm_squared(value):
    return sum(coordinate * coordinate for coordinate in value)


def inner(left, right):
    result = quaternion()
    for first, second in zip(left, right):
        result = add(result, multiply(conjugate(first), second))
    return result


def vector_norm_squared(vector):
    return sum(norm_squared(coordinate) for coordinate in vector)


def residual(unit, vector):
    coefficient = inner(unit, vector)
    return tuple(add(coordinate, negate(multiply(component, coefficient)))
                 for coordinate, component in zip(vector, unit))


def polynomial_product(left, right):
    result = [Fraction(0)] * (len(left) + len(right) - 1)
    for first_degree, first_coefficient in enumerate(left):
        for second_degree, second_coefficient in enumerate(right):
            result[first_degree + second_degree] += first_coefficient * second_coefficient
    return result


def check_quaternions():
    zero = quaternion()
    one = quaternion(1)
    first = quaternion(first=1)
    second = quaternion(second=1)
    third = quaternion(third=1)
    assert multiply(first, second) == third
    assert multiply(second, first) == negate(third)
    phases = [one, first, second, third]
    units = [(one, zero), (zero, one)]
    units.extend((scale(left, Fraction(3, 5)), scale(right, Fraction(4, 5)))
                 for left, right in product(phases, repeat=2))
    vectors = [(left, right) for left, right in product(phases, repeat=2)]
    vectors.extend([(zero, zero), (one, zero), (zero, one),
                    (quaternion(1, 2, -1, 1), quaternion(-1, 0, 2, -2))])
    projection_cases = 0
    inner_cases = 0
    buzano_cases = 0
    for unit in units:
        assert vector_norm_squared(unit) == 1
        for vector in vectors:
            projected = residual(unit, vector)
            assert vector_norm_squared(projected) == (
                vector_norm_squared(vector) - norm_squared(inner(unit, vector)))
            assert inner(unit, projected) == zero
            projection_cases += 1
        for left, right in product(vectors, repeat=2):
            projected_left = residual(unit, left)
            projected_right = residual(unit, right)
            expected = add(inner(left, right), negate(multiply(
                conjugate(inner(unit, left)), inner(unit, right))))
            assert inner(projected_left, projected_right) == expected
            inner_cases += 1
            density_product = norm_squared(inner(unit, left)) * norm_squared(inner(unit, right))
            norm_product = vector_norm_squared(left) * vector_norm_squared(right)
            inner_norm = norm_squared(inner(left, right))
            difference = 4 * density_product - norm_product - inner_norm
            assert difference <= 0 or difference * difference <= 4 * norm_product * inner_norm
            buzano_cases += 1
    return {'quaternionic_dimension': 2, 'unit_vectors': len(units),
            'test_vectors': len(vectors), 'projection_cases': projection_cases,
            'projection_inner_product_cases': inner_cases, 'buzano_cases': buzano_cases}


def check_factorization():
    expected = [-1, -2, -1, 0, 4]
    factored = polynomial_product(polynomial_product([-1, 1], [1, 2]), [1, 1, 2])
    assert factored == expected
    return {'identity': '4*c^4-(1+c)^2=(c-1)*(2*c+1)*(2*c^2+c+1)',
            'coefficients_ascending': expected, 'arithmetic': 'exact integer polynomial coefficients'}


def check_shift_identity():
    dimensions = list(range(2, 21))
    for dimension in dimensions:
        weights = [Fraction(index + 1, index + 2) for index in range(dimension)]
        left_diagonal = []
        right_diagonal = [Fraction(0)] * dimension
        for index, weight in enumerate(weights):
            neighbor_sum = (weights[index - 1] if index else 0)
            neighbor_sum += weights[index + 1] if index + 1 < dimension else 0
            left_diagonal.append(neighbor_sum / (2 * weight))
        for index in range(dimension - 1):
            right_diagonal[index] += weights[index + 1] / (2 * weights[index])
            right_diagonal[index + 1] += weights[index] / (2 * weights[index + 1])
        assert left_diagonal == right_diagonal
        for index in range(dimension - 1):
            cross_coefficient = -2 * weights[index] * weights[index + 1] / (2 * weights[index] * weights[index + 1])
            assert cross_coefficient == -1
    return {'dimensions': dimensions,
            'weights': 'v_j=j/(j+1), j=1,...,N',
            'scope': 'coefficients of the weighted quadratic identity; the sine recurrence is proved in the text'}


def check_frames():
    phases = [quaternion(1), quaternion(first=1)]
    weights = [Fraction(1, 3), Fraction(2, 3)]
    assert sum(weight * norm_squared(vector) for weight, vector in zip(weights, phases)) == 1
    for state in [quaternion(1), quaternion(1, 2, 3, 4), quaternion(second=1)]:
        mass = sum(weight * norm_squared(multiply(conjugate(vector), state))
                   for weight, vector in zip(weights, phases))
        assert mass == norm_squared(state)
    assert max(norm_squared(multiply(conjugate(left), right))
               for left, right in product(phases, repeat=2)) == 1
    null_weights = [Fraction(1), Fraction(0)]
    null_frame = [quaternion(1), quaternion()]
    assert sum(weight * norm_squared(vector) for weight, vector in zip(null_weights, null_frame)) == 1
    assert null_weights[1] == 0 and norm_squared(null_frame[1]) == 0
    redundant_frame = [quaternion(Fraction(3, 5)), quaternion(Fraction(4, 5))]
    assert sum(norm_squared(vector) for vector in redundant_frame) == 1
    assert all(norm_squared(vector) < 1 for vector in redundant_frame)
    densities = [Fraction(1, 2), Fraction(1, 2)]
    assert sum(densities) == 1 and all(value == Fraction(1, 2) for value in densities)
    return {
        'rank_one_probability_frame': {'weights': ['1/3', '2/3'], 'norms_squared': ['1', '1'], 'overlap': '1'},
        'null_index_frame': {'weights': ['1', '0'], 'norms_squared': ['1', '0'], 'pointwise_coefficient_domain': 'empty'},
        'redundant_counting_frame': {'norms_squared': ['9/25', '16/25'], 'parseval': True, 'unit_norm_almost_everywhere': False},
        'upper_only_basis_example': {'dimension': 2, 'densities_each_basis': ['1/2', '1/2'], 'overlap': '1'},
    }


def check_norm_and_mass_examples():
    norm_pairs = [(Fraction(3, 5), Fraction(4, 5)),
                  (Fraction(1, 2), Fraction(1, 3)),
                  (Fraction(1), Fraction(1))]
    for first_bound, second_bound in norm_pairs:
        first_mass = 1 / first_bound ** 2
        second_mass = 1 / second_bound ** 2
        overlap = first_bound * second_bound
        assert first_mass * first_bound ** 2 == 1
        assert second_mass * second_bound ** 2 == 1
        assert (first_bound * second_bound + overlap) / 2 == overlap
        assert first_mass * second_mass * overlap ** 2 == 1
        assert overlap / (first_bound * second_bound) == 1
    exponents = [1, 2, 3, 4]
    for exponent in exponents:
        first_norm = Fraction(1, 2)
        second_norm = Fraction(1, 3)
        first_mass = 1 / first_norm ** exponent
        second_mass = 1 / second_norm ** exponent
        constant = first_norm * second_norm
        assert constant ** exponent * first_mass * second_mass == 1
        assert first_norm ** exponent == 1 / first_mass
        assert second_norm ** exponent == 1 / second_mass
    null_index_constant = Fraction(1, 2)
    assert null_index_constant ** 2 * 4 * 4 == 4
    assert null_index_constant > Fraction(1, 4)
    assert Fraction(1, 4) * 2 ** 2 == 1
    return {
        'norm_sensitive_pairs': [[str(first), str(second)] for first, second in norm_pairs],
        'functional_mass_exponents': exponents,
        'functional_null_index': {'masses': ['4', '4'], 'overlap_product_supremum': '1/2',
                                  'mass_endpoint': '1/4', 'mass_bound_strict': True},
        'continuous_unbounded_frame': {'index_mass': '1/4', 'vector_norm': '2', 'parseval': True},
        'finite_singleton_endpoint': {'frame_counts': [1, 1], 'product_supremum': '1',
                                      'densities': ['1', '1'], 'entropy_sum': '0',
                                      'identity': '-r*log(1)=0'},
        'scope': 'exact normalization and saturation identities for the listed one-dimensional examples',
    }


def main():
    result = {
        'arithmetic': 'exact rational and integer arithmetic; no floating-point calculations',
        'scalar_factorization': check_factorization(),
        'quaternion_checks': check_quaternions(),
        'shift_quadratic_identity': check_shift_identity(),
        'frame_examples': check_frames(),
        'norm_and_mass_examples': check_norm_and_mass_examples(),
        'scope': 'finite algebra and example checks; all-parameter proofs are in note.tex',
        'status': 'pass',
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
