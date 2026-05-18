import streamlit as st


def pascal_triangle(n):
    triangle = []
    for i in range(n):
        row = [1] * (i + 1)
        for j in range(1, i):
            row[j] = triangle[i - 1][j - 1] + triangle[i - 1][j]
        triangle.append(row)
    return triangle


def binomial(n, k):
    if k < 0 or k > n:
        return 0
    res = 1
    for i in range(k):
        res *= (n - i)
        res //= (i + 1)
    return res


st.header("🏒 하키스틱 정리 (Hockey-Stick Identity)")
st.markdown("""
**하키스틱 정리**: 파스칼의 삼각형에서 대각선을 따라가면 그 합이 하키스틱 모양을 이룬다.

$$\\sum_{i=r}^{n} \\binom{i}{r} = \\binom{n+1}{r+1}$$
""")

col1, col2 = st.columns(2)
with col1:
    r = st.number_input("r (열 인덱스):", min_value=0, max_value=20, value=2, step=1, key="hockey_r")
with col2:
    n = st.number_input("n (마지막 행):", min_value=r, max_value=20, value=5, step=1, key="hockey_n")

# 계산
terms = [binomial(i, r) for i in range(r, n + 1)]
sum_left = sum(terms)
sum_right = binomial(n + 1, r + 1)
is_equal = sum_left == sum_right

# 공식 표시
formula = " + ".join([f"C({i},{r})" for i in range(r, n + 1)])
formula_markdown = (
    f"<div style='font-size:18px; line-height:1.4; margin-bottom:12px;'>"
    f"<strong><span style='color:#0066cc;'>{formula}</span> = "
    f"<span style='color:#d00000;'>C({n+1},{r+1})</span> = "
    f"<span style='color:#000000;'>{sum_left}</span></strong>"
    f"</div>"
)
st.markdown(formula_markdown, unsafe_allow_html=True)

# 계산 과정 표시
with st.expander("📊 계산 과정 보기"):
    terms_str = " + ".join([f"C({i},{r})" for i in range(r, n + 1)])
    st.write(f"**합계**: {terms_str}")
    terms_values = " + ".join(map(str, terms))
    st.write(f"**값**: {terms_values} = **{sum_left}**")
    st.write(f"**C({n+1}, {r+1})** = **{sum_right}**")
    st.write(f"✅ **동일: {is_equal}**" if is_equal else f"❌ **불일치: {is_equal}**")

# 시각화
st.subheader("📐 파스칼의 삼각형 시각화")
triangle_full = pascal_triangle(n + 2)
highlight_sum = {(i, r) for i in range(r, n + 1)}
highlight_result = {(n + 1, r + 1)}

# 텍스트 기반 피라미드 시각화
num_width = len(str(max(max(row) for row in triangle_full))) + 1
rows = []
for i, row in enumerate(triangle_full):
    row_cells = []
    for j, num in enumerate(row):
        content = str(num)
        if (i, j) in highlight_result:
            color = "#d00000"
        elif (i, j) in highlight_sum:
            color = "#0066cc"
        else:
            color = "#000000"
        cell = (
            f"<span style='display:inline-block; width:{num_width}ch; text-align:right; "
            f"font-family:monospace; color:{color};'>{content}</span>"
        )
        row_cells.append(cell)
    row_str = ''.join(row_cells)
    rows.append(row_str)
max_width = len(rows[-1])
pyramid_html = '<div style="text-align:center; font-family:monospace; line-height:1.8; background:#f5f5f5; padding:16px; border-radius:8px; white-space:nowrap;">'
for row_str in rows:
    centered = row_str.center(max_width)
    pyramid_html += centered + '<br/>'
pyramid_html += '</div>'
st.markdown(pyramid_html, unsafe_allow_html=True)

# 범례
st.markdown("""
**범례:**
- 파란색: 합계에 포함되는 항 (C(r,r), C(r+1,r), ..., C(n,r))
- 빨간색: 최종 결과 (C(n+1, r+1))
""")
