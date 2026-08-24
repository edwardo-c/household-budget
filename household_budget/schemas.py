from dataclasses import dataclass, field

DTYPE_REGISTRY = {
    'str': 'VARCHAR',
    'float': 'DECIMAL(5,2)',
    'date' : 'DATE',
    'int': 'INTEGER'
}

@dataclass
class Col:
    name: str
    rename: str
    dtype: str
    sql_type: str | None = None
    final_name: str | None = None

    def __post_init__(self):
        if self.sql_type is None:
            _stype = DTYPE_REGISTRY[self.dtype]
        
        if self.rename:
            _fname = self.rename
        else:
            _fname = self.name

        object.__setattr__(self, "final_name", _fname)
        object.__setattr__(self, "sql_type", _stype)

@dataclass
class Schema:
    cols: list[Col]
    
    # These cannot be passed to Schema(). They are strictly derived.
    expected_cols: list[str] = field(init=False)
    rename_map: dict[str, str] = field(init=False)
    sql_types: dict[str, str] = field(init=False)
    keep_cols: list[str] = field(init=False)

    def __post_init__(self):
        self.rename_map = {}
        self.sql_types = {}
        self.keep_cols = []
        self.expected_cols = []
        
        for c in self.cols:
            if c.rename is not None:
                self.rename_map[c.name] = c.rename
            self.sql_types[c.final_name] = c.sql_type
            self.keep_cols.append(c.final_name)
            self.expected_cols.append(c.name)

CHASE_CC_SCHEMA = Schema(cols=[
    Col(name='Transaction Date', rename='transaction_date', dtype='date'),
    Col(name='Description', rename='', dtype='date'),
    Col(name='Amount', rename='amount', dtype='float')
    ]
)