from typing import (
    List,
    Optional,
)

from rdflib import (
    Graph,
    URIRef,
)
from rdflib.namespace import DCTERMS

from fdk_rdf_parser.classes import Rule
from fdk_rdf_parser.rdf_utils import (
    cpsv_uri,
    object_value,
    resource_list,
    value_translations,
)
from fdk_rdf_parser.rdf_utils.utils import value_list
from .reference_data_code import extract_reference_language_list


def extract_rules(graph: Graph, subject: URIRef) -> Optional[List[Rule]]:
    values = []

    return values if len(values) > 0 else None
