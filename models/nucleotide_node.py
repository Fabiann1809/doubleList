import streamlit as st


class NucleotideNode:
    VALID_BASES = {"A", "T", "C", "G"}

    def __init__(self, base: str):
        base = base.upper().strip()
        if base not in self.VALID_BASES:
            raise ValueError(
                f"Invalid base '{base}'. Must be one of {self.VALID_BASES}."
            )
        self._base: str = base
        self.prev: "NucleotideNode | None" = None
        self.next: "NucleotideNode | None" = None

    @property
    def base(self) -> str:
        return self._base

    @base.setter
    def base(self, value: str) -> None:
        value = value.upper().strip()
        if value not in self.VALID_BASES:
            raise ValueError(
                f"Invalid base '{value}'. Must be one of {self.VALID_BASES}."
            )
        self._base = value

    def get_complement(self) -> str:
        complements = {"A": "T", "T": "A", "C": "G", "G": "C"}
        return complements[self._base]

    def __repr__(self) -> str:
        return f"NucleotideNode({self._base})"

    def __str__(self) -> str:
        return self._base
