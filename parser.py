def parse_query(query: str) -> dict:
    query = query.strip()
    # remove trailing semicolon if present
    if query.endswith(";"):
        query = query[:-1]

    # split into main parts
    upper = query.upper()
    if not upper.startswith("SELECT "):
        raise ValueError("Query must start with SELECT")

    # find FROM
    from_index = upper.find(" FROM ")
    if from_index == -1:
        raise ValueError("Missing FROM clause")

    select_part = query[7:from_index].strip()  # after 'SELECT '
    rest = query[from_index + 6 :]             # after 'FROM '
    # check for WHERE
    upper_rest = rest.upper()
    where_index = upper_rest.find(" WHERE ")
    if where_index == -1:
        table_part = rest.strip()
        where_part = None
    else:
        table_part = rest[:where_index].strip()
        where_part = rest[where_index + 7 :].strip()

    # columns
    if select_part == "*":
        select_cols = ["*"]
    else:
        select_cols = [c.strip() for c in select_part.split(",")]

    result = {
        "select_cols": select_cols,
        "from_table": table_part,
        "where": None,
    }

    if where_part:
        # support: column op value   (value may have quotes)
        tokens = where_part.split()
        if len(tokens) < 3:
            raise ValueError("Invalid WHERE clause")

        col = tokens[0]
        op = tokens[1]
        value_str = " ".join(tokens[2:])
        value_str = value_str.strip()

        # strip quotes if present
        if (value_str.startswith("'") and value_str.endswith("'")) or (
            value_str.startswith('"') and value_str.endswith('"')
        ):
            value = value_str[1:-1]
        else:
            # try int, then float, else keep as string
            try:
                value = int(value_str)
            except ValueError:
                try:
                    value = float(value_str)
                except ValueError:
                    value = value_str

        result["where"] = {"col": col, "op": op, "val": value}

    return result
