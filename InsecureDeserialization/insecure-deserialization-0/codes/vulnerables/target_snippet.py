import pickle


def deserialize_object(raw_payload: bytes):
    """
    VULNERABLE IMPLEMENTATION:
    Executes native object construction instructions from untrusted data.
    """
    return pickle.loads(raw_payload)
