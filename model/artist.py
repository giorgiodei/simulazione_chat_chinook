from dataclasses import dataclass


@dataclass(frozen=True)
class Artist:
    ArtistId: int
    Name: str

    def __str__(self):
        return self.Name if self.Name is not None else f"Artist {self.ArtistId}"

    def __hash__(self):
        return hash(self.ArtistId)
