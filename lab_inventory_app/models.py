from datetime import datetime
import uuid

class LabKit:
    def __init__(self, protocol, kit_type, expiry, accession, kit_id=None):
        self.id = str(kit_id or uuid.uuid4())
        self.protocol = protocol
        self.kit_type = kit_type
        self.expiry = expiry  # keep as string for simplicity
        self.accession = accession

    def to_dict(self):
        return {
            "id": self.id,
            "protocol": self.protocol,
            "kit_type": self.kit_type,
            "expiry": self.expiry,
            "accession": self.accession
        }