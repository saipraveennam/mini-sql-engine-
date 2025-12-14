def apply_where(rows, where_clause):
    if where_clause is None:
        return rows

    col = where_clause["col"]
    op = where_clause["op"]
    val = where_clause["val"]

    def match(row_value, op, val):
        if op == "=":
            return row_value == val
        if op == "!=":
            return row_value != val
        # for numeric comparisons, try to convert
        try:
            rv_num = float(row_value)
            val_num = float(val)
        except (TypeError, ValueError):
            return False
        if op == ">":
            return rv_num > val_num
        if op == "<":
            return rv_num < val_num
        if op == ">=":
            return rv_num >= val_num
        if op == "<=":
            return rv_num <= val_num
        raise ValueError(f"Unsupported operator: {op}")

    filtered = []
    for row in rows:
        if col not in row:
            raise KeyError(f"Column not found in WHERE: {col}")
        if match(row[col], op, val):
            filtered.append(row)
    return filtered

def apply_select(rows, select_cols):
    if select_cols == ["*"]:
        return rows
    projected = []
    for row in rows:
        new_row = {}
        for col in select_cols:
            if col not in row:
                raise KeyError(f"Selected column does not exist: {col}")
            new_row[col] = row[col]
        projected.append(new_row)
    return projected

def execute_query(rows, parsed):
    where_clause = parsed.get("where")
    select_cols = parsed.get("select_cols", ["*"])

    # 1) filter
    filtered = apply_where(rows, where_clause)

    # 2) aggregation: support COUNT(*) and COUNT(col)
    if len(select_cols) == 1 and select_cols[0].upper().startswith("COUNT"):
        col_part = select_cols[0][6:-1].strip()  # inside COUNT(...)
        if col_part == "*":
            count_value = len(filtered)
        else:
            non_null = [r[col_part] for r in filtered if r.get(col_part) not in (None, "")]
            count_value = len(non_null)
        return [{"count": count_value}]

    # 3) projection
    projected = apply_select(filtered, select_cols)
    return projected
