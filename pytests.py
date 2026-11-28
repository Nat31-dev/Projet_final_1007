import pytest
import tester_prediction

DOM, NIV = tester_prediction.liste_domaine, tester_prediction.liste_niveaux
USA, PRO, POL = tester_prediction.liste_usages, tester_prediction.liste_prompt, tester_prediction.liste_politique

VALID = dict(
    domaine=3, niveau=1, gpa_avant="3.5", heure_ia_semaine="12.5",
    usage_principal=1, prompt_engineering=2, outils_ia=3, abonnement=1,
    etude="8", dependance=4, politique=0, anxiete=5,
)

ALL_INVALID = dict(
    domaine=99, niveau=99, gpa_avant="abc", heure_ia_semaine="-1",
    usage_principal=99, prompt_engineering=99, outils_ia=11, abonnement=1,
    etude="x", dependance=-1, politique=99, anxiete=11,
)


def call(**changes):
    """Appelle la fonction avec une entrée valide, remplacant les champs entrée précédemment"""
    return tester_prediction.execute_prediction_test(**{**VALID, **changes})


# ---------- Cas Usuels ----------

@pytest.mark.parametrize("changes", [
    {},
    {"gpa_avant": "3.5"},
    {"gpa_avant": " 3.5 "},
    {"gpa_avant": "+3.5"},
    {"gpa_avant": ".5"},
    {"gpa_avant": "3."},
    {"gpa_avant": "1e0"},
    {"heure_ia_semaine": "0.25"},
    {"etude": "100"},
    {"abonnement": 0},
    {"domaine": 0, "niveau": 3, "usage_principal": 4, "prompt_engineering": 0, "politique": 2},
])
def test_valid_inputs_return_zero(changes):
    assert call(**changes) == 0


# ---------- Limites ----------

@pytest.mark.parametrize("field, value", [
    ("gpa_avant", "0"), ("gpa_avant", "0.0"), ("gpa_avant", "-0"),
    ("gpa_avant", "4"), ("gpa_avant", "4.0"),
    ("heure_ia_semaine", "0"), ("etude", "0"),
    ("outils_ia", 0), ("outils_ia", 10),
    ("dependance", 0), ("dependance", 10),
    ("anxiete", 0), ("anxiete", 10),
    # first and last index of every list
    ("domaine", 0), ("domaine", len(DOM) - 1),
    ("niveau", 0), ("niveau", len(NIV) - 1),
    ("usage_principal", 0), ("usage_principal", len(USA) - 1),
    ("prompt_engineering", 0), ("prompt_engineering", len(PRO) - 1),
    ("politique", 0), ("politique", len(POL) - 1),
    ("domaine", -1), ("domaine", -len(DOM)),
])
def test_boundary_values_accepted(field, value):
    assert call(**{field: value}) == 0


@pytest.mark.parametrize("field, value", [
    ("gpa_avant", "-0.0001"), ("gpa_avant", "4.0000001"),
    ("gpa_avant", "inf"), ("gpa_avant", "-inf"),
    ("heure_ia_semaine", "-0.0001"), ("heure_ia_semaine", "-inf"),
    ("etude", "-0.0001"),
    ("outils_ia", -1), ("outils_ia", 11),
    ("dependance", -1), ("dependance", 11),
    ("anxiete", -1), ("anxiete", 11),
    ("domaine", len(DOM)), ("domaine", -len(DOM) - 1),
    ("niveau", len(NIV)), ("niveau", -len(NIV) - 1),
    ("usage_principal", len(USA)),
    ("prompt_engineering", len(PRO)),
    ("politique", len(POL)),
    ("domaine", 10**100),
])
def test_just_outside_bounds_counts_one_error(field, value):
    assert call(**{field: value}) == 1


# ---------- Erreurs attrapées par la fonction ----------

@pytest.mark.parametrize("field", ["gpa_avant", "heure_ia_semaine", "etude"])
@pytest.mark.parametrize("value", ["abc", "3,5", "", "   ", "--1", "1e", "3.5.1"])
def test_non_numeric_string_counts_one_error(field, value):
    assert call(**{field: value}) == 1


@pytest.mark.parametrize("changes, expected", [
    ({"gpa_avant": "abc", "heure_ia_semaine": "abc", "etude": "abc"}, 3),
    ({"gpa_avant": "5", "heure_ia_semaine": "-1", "etude": "-1"}, 3),
    ({"domaine": 99, "niveau": 99}, 2),
    ({"outils_ia": 11, "dependance": -1, "anxiete": 11}, 3),
    (ALL_INVALID, 11),
])
def test_errors_add_up(changes, expected):
    assert call(**changes) == expected


# ---------- Comportements douteux ----------

@pytest.mark.parametrize("field, value", [
    ("gpa_avant", "nan"),
    ("heure_ia_semaine", "nan"),
    ("etude", "nan"),
    ("heure_ia_semaine", "inf"),
    ("etude", "inf"),
    ("abonnement", 2),
    ("abonnement", -1),
    ("abonnement", 10**9),
])
def test_absurd_values_currently_accepted(field, value):
    assert call(**{field: value}) == 0


# ---------- Cas d'erreurs non gérées (pytest.raises) ----------

def test_incorrect_call_raises_type_error():
    with pytest.raises(TypeError, match="argument"):
        tester_prediction.execute_prediction_test()

    missing_one = {k: v for k, v in VALID.items() if k != "anxiete"}
    with pytest.raises(TypeError, match="argument"):
        tester_prediction.execute_prediction_test(**missing_one)

    with pytest.raises(TypeError, match="argument"):
        call(inconnu=1)

    with pytest.raises(TypeError, match="argument"):
        tester_prediction.execute_prediction_test(*VALID.values(), 0)