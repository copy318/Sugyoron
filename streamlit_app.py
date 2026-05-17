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

st.title("파스칼의 삼각형 (Pascal's Triangle)")

# 기본 파스칼 삼각형
st.write("행의 개수에 따른 파스칼의 삼각형을 살펴보자")
n = st.number_input("행의 개수를 입력하세요:", min_value=0, max_value=20, value=5, step=1)

triangle = pascal_triangle(n)

st.subheader(f"행 {n}개의 파스칼의 삼각형:")

# 텍스트 기반 피라미드 모양 파스칼 삼각형
if triangle:
    num_width = len(str(max(max(row) for row in triangle))) + 1
    rows = []
    for row in triangle:
        row_str = ' '.join(str(num).rjust(num_width) for num in row)
        rows.append(row_str)
    max_width = len(rows[-1])
    pyramid_html = '<div style="text-align:center; font-family:monospace; line-height:1.8; background:#f5f5f5; padding:16px; border-radius:8px;">'
    for row_str in rows:
        centered = row_str.center(max_width)
        pyramid_html += centered + '<br/>'
    pyramid_html += '</div>'
    st.markdown(pyramid_html, unsafe_allow_html=True)
else:
    st.write("행이 없습니다. 0 이상의 값을 입력해주세요.")

st.markdown("<div style='margin-top: 40px;'></div>", unsafe_allow_html=True)
