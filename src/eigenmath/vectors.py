class Vector:
    def __init__(self, entries):
        self.entries = entries
        
        if not isinstance(self.entries, list): 
            raise TypeError("Vector entries must be a list!")
        
        if len(self.entries) == 0:
            raise ValueError("Vector objects must contain at least one entry!")
        
        for i in range(len(self.entries)):
            if not isinstance(self.entries[i], (float, int)):
                raise TypeError("Vector entries must be floats or integers!")

    def __len__(self):
        return len(self.entries)
    
    def __getitem__(self, key):
        return self.entries[key]
    
    