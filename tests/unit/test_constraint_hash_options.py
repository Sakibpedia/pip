from pip._internal.req.constructors import install_req_from_line
from pip._internal.resolution.resolvelib.base import Constraint
from pip._internal.utils.hashes import Hashes
from pip._vendor.packaging.specifiers import SpecifierSet


def test_constraint_and_hash_options_intersection_preserves_order() -> None:
    constraint = Constraint(
        SpecifierSet(), Hashes(), {"sha256": ["a", "b", "c"]}, frozenset()
    )
    requirement = install_req_from_line("fake==1.0")
    requirement.hash_options = {"sha256": ["c", "b", "d"]}

    result = constraint & requirement

    assert result.hash_options == {"sha256": ["c", "b"]}
