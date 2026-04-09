import random
from models.nucleotide_node import NucleotideNode


class DNAChain:

    def __init__(self):
        self._head: NucleotideNode | None = None
        self._tail: NucleotideNode | None = None
        self._size: int = 0

    @property
    def head(self) -> NucleotideNode | None:
        return self._head

    @property
    def tail(self) -> NucleotideNode | None:
        return self._tail

    @property
    def size(self) -> int:
        return self._size

    @property
    def is_empty(self) -> bool:
        return self._size == 0

    def insert_at_start(self, base: str) -> None:
        new_node = NucleotideNode(base)

        if self.is_empty:
            self._head = new_node
            self._tail = new_node
        else:
            new_node.next = self._head
            self._head.prev = new_node
            self._head = new_node

        self._size += 1

    def insert_at_end(self, base: str) -> None:
        new_node = NucleotideNode(base)

        if self.is_empty:
            self._head = new_node
            self._tail = new_node
        else:
            new_node.prev = self._tail
            self._tail.next = new_node
            self._tail = new_node

        self._size += 1

    def insert_at_position(self, position: int, base: str) -> None:
        if position < 0 or position > self._size:
            raise IndexError(f"Position {position} is out of range [0, {self._size}].")

        if position == 0:
            self.insert_at_start(base)
            return

        if position == self._size:
            self.insert_at_end(base)
            return

        new_node = NucleotideNode(base)
        current = self._get_node_at(position)

        new_node.prev = current.prev
        new_node.next = current
        current.prev.next = new_node
        current.prev = new_node

        self._size += 1

    def delete_at_position(self, position: int) -> str:
        """
        Delete the nucleotide at a specific position.

        Args:
            position: The zero-based index of the nucleotide to delete.

        Returns:
            The base of the deleted nucleotide.

        Raises:
            IndexError: If the position is out of range or chain is empty.
        """
        if self.is_empty:
            raise IndexError("Cannot delete from an empty chain.")

        if position < 0 or position >= self._size:
            raise IndexError(
                f"Position {position} is out of range [0, {self._size - 1}]."
            )

        target = self._get_node_at(position)
        deleted_base = target.base

        if self._size == 1:
            self._head = None
            self._tail = None
        elif target == self._head:
            self._head = target.next
            self._head.prev = None
        elif target == self._tail:
            self._tail = target.prev
            self._tail.next = None
        else:
            target.prev.next = target.next
            target.next.prev = target.prev

        target.prev = None
        target.next = None
        self._size -= 1

        return deleted_base

    def substitute(self, position: int, new_base: str) -> str:
        """
        Replace the nucleotide base at a specific position (point mutation).

        Args:
            position: The zero-based index of the nucleotide to mutate.
            new_base: The new base to set ('A', 'T', 'C', or 'G').

        Returns:
            The original base before mutation.

        Raises:
            IndexError: If the position is out of range.
        """
        if position < 0 or position >= self._size:
            raise IndexError(
                f"Position {position} is out of range [0, {self._size - 1}]."
            )

        target = self._get_node_at(position)
        old_base = target.base
        target.base = new_base
        return old_base

    def splice(self, start: int, end: int) -> list[str]:
        """
        Remove a range of nucleotides from the chain (RNA splicing simulation).

        Args:
            start: The start position (inclusive, zero-based).
            end: The end position (inclusive, zero-based).

        Returns:
            A list of the removed bases.

        Raises:
            IndexError: If the range is invalid.
        """
        if start < 0 or end >= self._size or start > end:
            raise IndexError(
                f"Invalid splice range [{start}, {end}] for chain of size {self._size}."
            )

        removed_bases = []
        # Delete from start position repeatedly (as each deletion shifts indices)
        for _ in range(end - start + 1):
            removed_bases.append(self.delete_at_position(start))

        return removed_bases

    def traverse_forward(self) -> list[str]:
        """
        Traverse the chain from head to tail (5' to 3' direction).

        Returns:
            A list of bases in forward order.
        """
        result = []
        current = self._head
        while current is not None:
            result.append(current.base)
            current = current.next
        return result

    def traverse_backward(self) -> list[str]:
        """
        Traverse the chain from tail to head (3' to 5' direction).

        Returns:
            A list of bases in reverse order.
        """
        result = []
        current = self._tail
        while current is not None:
            result.append(current.base)
            current = current.prev
        return result

    def search_pattern(self, pattern: str) -> list[int]:
        """
        Search for all occurrences of a nucleotide pattern in the chain.

        Args:
            pattern: A string of bases to search for (e.g., "GATTACA").

        Returns:
            A list of starting positions where the pattern was found.
        """
        if not pattern or len(pattern) > self._size:
            return []

        pattern = pattern.upper().strip()
        positions = []
        current = self._head
        index = 0

        while current is not None:
            if self._match_pattern_at(current, pattern):
                positions.append(index)
            current = current.next
            index += 1

        return positions

    def _match_pattern_at(self, start_node: NucleotideNode, pattern: str) -> bool:
        """Check if a pattern matches starting from a given node."""
        current = start_node
        for char in pattern:
            if current is None or current.base != char:
                return False
            current = current.next
        return True

    def get_complement(self) -> list[str]:
        """
        Get the complementary strand (A<->T, C<->G).

        Returns:
            A list of complementary bases.
        """
        result = []
        current = self._head
        while current is not None:
            result.append(current.get_complement())
            current = current.next
        return result

    def generate_random(self, length: int) -> None:
        """
        Generate a random DNA chain of a given length, replacing any existing chain.

        Args:
            length: The number of nucleotides to generate.

        Raises:
            ValueError: If length is not positive.
        """
        if length <= 0:
            raise ValueError("Length must be a positive integer.")

        self.clear()
        bases = ["A", "T", "C", "G"]
        for _ in range(length):
            self.insert_at_end(random.choice(bases))

    def clear(self) -> None:
        """Remove all nucleotides from the chain."""
        current = self._head
        while current is not None:
            next_node = current.next
            current.prev = None
            current.next = None
            current = next_node

        self._head = None
        self._tail = None
        self._size = 0

    def to_sequence(self) -> str:
        """Get the full chain as a string sequence."""
        return "".join(self.traverse_forward())

    def to_dict_list(self) -> list[dict]:
        """
        Serialize the chain for UI rendering.

        Returns:
            A list of dicts with base, position, has_prev, and has_next.
        """
        result = []
        current = self._head
        index = 0

        while current is not None:
            result.append({
                "base": current.base,
                "position": index,
                "has_prev": current.prev is not None,
                "has_next": current.next is not None,
            })
            current = current.next
            index += 1

        return result

    def count_bases(self) -> dict[str, int]:
        """
        Count the occurrences of each base in the chain.

        Returns:
            A dictionary mapping each base to its count.
        """
        counts = {"A": 0, "T": 0, "C": 0, "G": 0}
        current = self._head
        while current is not None:
            counts[current.base] += 1
            current = current.next
        return counts

    def _get_node_at(self, position: int) -> NucleotideNode:
        """
        Get the node at a specific position. Optimizes by traversing
        from the nearest end (head or tail).

        Args:
            position: Zero-based index.

        Returns:
            The NucleotideNode at the given position.
        """
        # Optimization: traverse from the closer end
        if position <= self._size // 2:
            current = self._head
            for _ in range(position):
                current = current.next
        else:
            current = self._tail
            for _ in range(self._size - 1 - position):
                current = current.prev

        return current

    def __len__(self) -> int:
        return self._size

    def __repr__(self) -> str:
        return f"DNAChain(size={self._size}, sequence='{self.to_sequence()}')"

    def __str__(self) -> str:
        return self.to_sequence()
