#pragma once
#define _USE_MATH_DEFINES
#include <cmath>
#include <vector>
#include <afxwin.h>

class CCIExp5Dlg : public CDialogEx
{
public:
    CCIExp5Dlg(CWnd* pParent = nullptr);

protected:
    DECLARE_MESSAGE_MAP()

private:
    std::vector<int> X, Y, C;
    int N = 0;
    int T = 0;
    std::vector<int> XX, YY;
    int M = 0;
    int XY[500][500] = { 0 };
    HICON m_hIcon;

    void Clear(CDC* pDC);
    void Line_JH(CDC* pDC, int xs, int ys, int xe, int ye, COLORREF color);
    void BezierN(CDC* pDC, const std::vector<int>& x, const std::vector<int>& y, float dt, COLORREF color);
    void BSpline2(CDC* pDC, const std::vector<int>& x, const std::vector<int>& y, float dt, COLORREF color);
    void DrawParametricCurve(CDC* pDC, COLORREF color);
    void DrawParametricSurface(CDC* pDC, COLORREF color);
    void DrawBezierSurface(CDC* pDC, COLORREF color);

    afx_msg void OnBnClickedButton1();
    afx_msg void OnBnClickedButton2();
    afx_msg void OnBnClickedButton3();
    afx_msg void OnBnClickedButton4();
    afx_msg void OnBnClickedButton5();
    afx_msg BOOL OnInitDialog();
};