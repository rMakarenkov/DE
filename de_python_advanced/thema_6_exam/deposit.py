def deposit_result(value, p, m_count):
    if m_count == 0:
        return value

    percent = value * p
    result = value + percent

    return deposit_result(result, p, m_count - 1)


print(deposit_result(50000, 0.05, 10))  # 81444.73133887208
