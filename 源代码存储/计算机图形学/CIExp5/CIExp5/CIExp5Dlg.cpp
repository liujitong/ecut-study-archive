#include "pch.h"
#include "framework.h"
#include "CIExp5.h"
#include "CIExp5Dlg.h"
#include "afxdialogex.h"

#ifdef _DEBUG
#define new DEBUG_NEW
#endif

CCIExp5Dlg::CCIExp5Dlg(CWnd* pParent /*=nullptr*/)
    : CDialogEx(IDD_CIEXP5_DIALOG, pParent)
    , N(0)
    , T(0)
    , M(0)
    , m_hIcon(nullptr)
{
    memset(XY, 0, sizeof(XY));
}

BEGIN_MESSAGE_MAP(CCIExp5Dlg, CDialogEx)
    ON_WM_SYSCOMMAND()
    ON_WM_PAINT()
    ON_WM_QUERYDRAGICON()
    ON_BN_CLICKED(IDC_BUTTON1, &CCIExp5Dlg::OnBnClickedButton1)
    ON_BN_CLICKED(IDC_BUTTON2, &CCIExp5Dlg::OnBnClickedButton2)
    ON_BN_CLICKED(IDC_BUTTON3, &CCIExp5Dlg::OnBnClickedButton3)
    ON_BN_CLICKED(IDC_BUTTON4, &CCIExp5Dlg::OnBnClickedButton4)
    ON_BN_CLICKED(IDC_BUTTON5, &CCIExp5Dlg::OnBnClickedButton5)
END_MESSAGE_MAP()

BOOL CCIExp5Dlg::OnInitDialog()
{
    CDialogEx::OnInitDialog();

    ASSERT((IDM_ABOUTBOX & 0xFFF0) == IDM_ABOUTBOX);
    ASSERT(IDM_ABOUTBOX < 0xF000);

    CMenu* pSysMenu = GetSystemMenu(FALSE);
    if (pSysMenu != nullptr)
    {
        CString strAboutMenu;
        if (strAboutMenu.LoadString(IDS_ABOUTBOX))
        {
            pSysMenu->AppendMenu(MF_SEPARATOR);
            pSysMenu->AppendMenu(MF_STRING, IDM_ABOUTBOX, strAboutMenu);
        }
    }

    m_hIcon = AfxGetApp()->LoadIcon(IDR_MAINFRAME);
    SetIcon(m_hIcon, TRUE);
    SetIcon(m_hIcon, FALSE);

    return TRUE;
}

void CCIExp5Dlg::Clear(CDC* pDC) {
    for (int i = 0; i < N; i++) {
        pDC->SetPixel(X[i], Y[i], C[i]);
        XY[X[i]][Y[i]] = 0;
    }
    N = 0;
}

void CCIExp5Dlg::Line_JH(CDC* pDC, int xs, int ys, int xe, int ye, COLORREF color) {
    float k = 0.0f;
    bool vertical = false;

    if (xe != xs) {
        k = static_cast<float>(ye - ys) / (xe - xs);
    }
    else {
        vertical = true;
    }

    if (!vertical && abs(ye - ys) <= abs(xe - xs)) {
        if (xe < xs) {
            std::swap(xs, xe);
            std::swap(ys, ye);
        }

        float y = ys;
        for (int x = xs; x <= xe; x++) {
            int yy = static_cast<int>(y + 0.5f);
            if (x >= 0 && x < 500 && yy >= 0 && yy < 500) {
                if (XY[x][yy] == 0) {
                    XY[x][yy] = 1;
                    C.push_back(pDC->GetPixel(x, yy));
                    X.push_back(x);
                    Y.push_back(yy);
                    pDC->SetPixel(x, yy, color);
                }
            }
            y += k;
        }
    }
    else {
        if (ye < ys) {
            std::swap(xs, xe);
            std::swap(ys, ye);
        }

        float x = xs;
        float slope = vertical ? 0.0f : static_cast<float>(xe - xs) / (ye - ys);
        for (int y = ys; y <= ye; y++) {
            int xx = static_cast<int>(x + 0.5f);
            if (xx >= 0 && xx < 500 && y >= 0 && y < 500) {
                if (XY[xx][y] == 0) {
                    XY[xx][y] = 1;
                    C.push_back(pDC->GetPixel(xx, y));
                    X.push_back(xx);
                    Y.push_back(y);
                    pDC->SetPixel(xx, y, color);
                }
            }
            x += slope;
        }
    }
}

void CCIExp5Dlg::BezierN(CDC* pDC, const std::vector<int>& x, const std::vector<int>& y, float dt, COLORREF color) {
    int n = static_cast<int>(x.size()) - 1;
    float x1 = x[0], y1 = y[0];
    for (float t = 0.0f; t <= 1.00001f; t += dt) {
        float x2 = 0.0f, y2 = 0.0f;
        for (int i = 0; i <= n; i++) {
            float b = 1.0f;
            for (int k = 0; k < i; k++) b *= t;
            for (int k = 0; k < n - i; k++) b *= (1.0f - t);
            b *= static_cast<float>(tgamma(n + 1) / (tgamma(i + 1) * tgamma(n - i + 1)));
            x2 += x[i] * b;
            y2 += y[i] * b;
        }
        Line_JH(pDC, static_cast<int>(x1), static_cast<int>(y1),
            static_cast<int>(x2), static_cast<int>(y2), color);
        x1 = x2;
        y1 = y2;
    }
}

void CCIExp5Dlg::BSpline2(CDC* pDC, const std::vector<int>& x, const std::vector<int>& y, float dt, COLORREF color) {
    int n = static_cast<int>(x.size()) - 1;
    for (int i = 0; i < n - 1; i++) {
        if (i + 2 >= x.size()) break;

        float x1 = (x[i] + x[i + 1]) * 0.5f;
        float y1 = (y[i] + y[i + 1]) * 0.5f;
        for (float t = 0.0f; t <= 1.0001f; t += dt) {
            float n0 = (1.0f - t) * (1.0f - t) * 0.5f;
            float n1 = (-2.0f * t * t + 2.0f * t + 1.0f) * 0.5f;
            float n2 = t * t * 0.5f;
            float x2 = x[i] * n0 + x[i + 1] * n1 + x[i + 2] * n2;
            float y2 = y[i] * n0 + y[i + 1] * n1 + y[i + 2] * n2;
            Line_JH(pDC, static_cast<int>(x1), static_cast<int>(y1),
                static_cast<int>(x2), static_cast<int>(y2), color);
            x1 = x2;
            y1 = y2;
        }
    }
}

void CCIExp5Dlg::DrawParametricCurve(CDC* pDC, COLORREF color) {
    float a = 200.0f, b = 100.0f;
    std::vector<int> x, y;
    for (float t = 0.0f; t <= 2.0f * static_cast<float>(M_PI); t += 0.01f) {
        x.push_back(static_cast<int>(a * cos(t)) + 250);
        y.push_back(static_cast<int>(b * sin(t)) + 250);
    }
    for (size_t i = 1; i < x.size(); i++) {
        Line_JH(pDC, x[i - 1], y[i - 1], x[i], y[i], color);
    }
}

void CCIExp5Dlg::DrawParametricSurface(CDC* pDC, COLORREF color) {
    float r = 150.0f;
    float delta_u = static_cast<float>(M_PI) / 20.0f;
    float delta_v = static_cast<float>(2.0f * M_PI) / 10.0f;

    for (float u = 0.0f; u <= static_cast<float>(M_PI); u += delta_u) {
        for (float v = 0.0f; v <= 2.0f * static_cast<float>(M_PI); v += delta_v) {
            int x1 = static_cast<int>(r * sin(u) * cos(v)) + 250;
            int y1 = static_cast<int>(r * sin(u) * sin(v)) + 250;
            int x2 = static_cast<int>(r * sin(u + delta_u) * cos(v)) + 250;
            int y2 = static_cast<int>(r * sin(u + delta_u) * sin(v)) + 250;
            Line_JH(pDC, x1, y1, x2, y2, color);
        }
    }
}

void CCIExp5Dlg::DrawBezierSurface(CDC* pDC, COLORREF color) {
    std::vector<std::vector<CPoint>> controlPoints(4, std::vector<CPoint>(4));
    for (int i = 0; i < 4; i++) {
        for (int j = 0; j < 4; j++) {
            controlPoints[i][j] = CPoint(100 + i * 50, 100 + j * 50);
        }
    }

    for (float u = 0.0f; u <= 1.0f; u += 0.1f) {
        for (float v = 0.0f; v <= 1.0f; v += 0.1f) {
            float x = 0.0f, y = 0.0f;
            for (int i = 0; i < 4; i++) {
                for (int j = 0; j < 4; j++) {
                    float bu = pow(1.0f - u, 3 - i) * pow(u, i) *
                        static_cast<float>(tgamma(4) / (tgamma(i + 1) * tgamma(4 - i)));
                    float bv = pow(1.0f - v, 3 - j) * pow(v, j) *
                        static_cast<float>(tgamma(4) / (tgamma(j + 1) * tgamma(4 - j)));
                    x += controlPoints[i][j].x * bu * bv;
                    y += controlPoints[i][j].y * bu * bv;
                }
            }
            pDC->SetPixel(static_cast<int>(x), static_cast<int>(y), color);
        }
    }
}

void CCIExp5Dlg::OnBnClickedButton1() {
    CDC* pDC = GetDC();
    Clear(pDC);
    DrawParametricCurve(pDC, RGB(255, 0, 0));
    ReleaseDC(pDC);
}

void CCIExp5Dlg::OnBnClickedButton2() {
    CDC* pDC = GetDC();
    Clear(pDC);
    DrawParametricSurface(pDC, RGB(0, 255, 0));
    ReleaseDC(pDC);
}

void CCIExp5Dlg::OnBnClickedButton3() {
    CDC* pDC = GetDC();
    Clear(pDC);

    // 预设4个控制点（形成菱形）
    XX = { 150, 350, 150, 350 };
    YY = { 150, 150, 350, 350 };

    BezierN(pDC, XX, YY, 0.01f, RGB(255, 0, 0));
    ReleaseDC(pDC);
}

void CCIExp5Dlg::OnBnClickedButton4() {
    CDC* pDC = GetDC();
    Clear(pDC);

    // 预设3个控制点（三角形）
    XX = { 100, 400, 250 };
    YY = { 100, 100, 400 };

    BSpline2(pDC, XX, YY, 0.01f, RGB(0, 255, 0));
    ReleaseDC(pDC);
}

void CCIExp5Dlg::OnBnClickedButton5() {
    CDC* pDC = GetDC();
    Clear(pDC);
    DrawBezierSurface(pDC, RGB(0, 0, 255));
    ReleaseDC(pDC);
}