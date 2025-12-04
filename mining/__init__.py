"""
2_mining - Mining & Proof of Work

This package contains the mining algorithm and Proof of Work implementation.
"""

from .proof_of_work import ProofOfWork, mine_block

__all__ = ['ProofOfWork', 'mine_block']
