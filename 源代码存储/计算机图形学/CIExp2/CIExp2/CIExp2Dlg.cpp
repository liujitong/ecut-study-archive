#include "pch.h"
#include "framework.h"
#include "CIExp2.h"
#include <stack> // 添加头文件
#include <vector>      // 添加向量容器头文件
#include <algorithm>   // 添加排序函数头文件
#include <cmath>       // 添加数学函数头文件
#include "CIExp2Dlg.h"
#include <afxdtctl.h> // MFC的CImage类

#ifdef _DEBUG
#define new DEBUG_NEW
#endif

// CCIExp2Dlg 构造函数
CCIExp2Dlg::CCIExp2Dlg(CWnd* pParent /*=nullptr*/)
    : CDialogEx(IDD_CIEXP2_DIALOG, pParent), m_bDrawing(false)
{
    m_hIcon = AfxGetApp()->LoadIcon(IDR_MAINFRAME);
}

void CCIExp2Dlg::DoDataExchange(CDataExchange* pDX)
{
    CDialogEx::DoDataExchange(pDX);
}

BEGIN_MESSAGE_MAP(CCIExp2Dlg, CDialogEx)
    ON_WM_SYSCOMMAND()
    ON_WM_PAINT()
    ON_WM_QUERYDRAGICON()
    ON_BN_CLICKED(But_Seed, &CCIExp2Dlg::OnBnClickedSeed) // 修改按钮ID为 But_Seed
    ON_WM_LBUTTONDOWN()
    ON_WM_RBUTTONDOWN()
    ON_BN_CLICKED(But_ScanLine, &CCIExp2Dlg::OnBnClickedScanline)

END_MESSAGE_MAP()

// 初始化对话框
BOOL CCIExp2Dlg::OnInitDialog()
{
    CDialogEx::OnInitDialog();

    // 设置图标
    SetIcon(m_hIcon, TRUE);   // 设置大图标
    SetIcon(m_hIcon, FALSE);  // 设置小图标

    // 获取控件区域
    CWnd* pStatic = GetDlgItem(IDC_STATIC);
    if (pStatic)
    {
        pStatic->GetWindowRect(&m_rcControlArea);
        ScreenToClient(&m_rcControlArea); // 转换到对话框客户区坐标
        m_ptControlOrigin = m_rcControlArea.TopLeft();
    }

    return TRUE;  // 返回 TRUE 除非将焦点设置到控件
}

// 系命令处理（移除关于对话框相关代码）
void CCIExp2Dlg::OnSysCommand(UINT nID, LPARAM lParam)
{
    CDialogEx::OnSysCommand(nID, lParam); // 直接调用基类
}

// 绘制对话框
void CCIExp2Dlg::OnPaint()
{
    if (IsIconic())
    {
        CPaintDC dc(this); // 设备上下文用于绘制

        SendMessage(WM_ICONERASEBKGND, reinterpret_cast<WPARAM>(dc.GetSafeHdc()), 0);

        // 使图标在工作区矩形中居中
        int cxIcon = GetSystemMetrics(SM_CXICON);
        int cyIcon = GetSystemMetrics(SM_CYICON);
        CRect rect;
        GetClientRect(&rect);
        int x = (rect.Width() - cxIcon + 1) / 2;
        int y = (rect.Height() - cyIcon + 1) / 2;

        // 绘制图标
        dc.DrawIcon(x, y, m_hIcon);
    }
    else
    {
        CDialogEx::OnPaint();
    }
}

// 查询拖动图标
HCURSOR CCIExp2Dlg::OnQueryDragIcon()
{
    return static_cast<HCURSOR>(m_hIcon);
}

// 鼠标左键点击处理
// 鼠标左键点击处理
void CCIExp2Dlg::OnLButtonDown(UINT nFlags, CPoint point)
{
    CPoint ptClient = point;
    if (!m_rcControlArea.PtInRect(ptClient)) return;

    ptClient -= m_ptControlOrigin;

    if (!m_bDrawing) {
        m_PolyPoints.RemoveAll();
        m_bDrawing = true;
    }

    m_PolyPoints.Add(ptClient);

    // 实时绘制
    CWnd* pStatic = GetDlgItem(IDC_STATIC);
    CDC* pDC = pStatic->GetDC();
    if (m_PolyPoints.GetSize() > 1) {
        pDC->MoveTo(m_PolyPoints[m_PolyPoints.GetSize() - 2]);
        pDC->LineTo(ptClient);
    }
    pDC->Ellipse(ptClient.x - 2, ptClient.y - 2, ptClient.x + 2, ptClient.y + 2);
    ReleaseDC(pDC);

    CDialogEx::OnLButtonDown(nFlags, point);
}

// 鼠标右键点击处理
void CCIExp2Dlg::OnRButtonDown(UINT nFlags, CPoint point)
{
    if (m_bDrawing && m_PolyPoints.GetSize() >= 3) {
        // 检查闭合条件（首尾点距离<5像素）
        CPoint first = m_PolyPoints[0];
        CPoint last = m_PolyPoints[m_PolyPoints.GetSize() - 1];
        double distance = sqrt(pow(first.x - last.x, 2) + pow(first.y - last.y, 2));

        if (distance < 5.0) { // 自动闭合
            m_PolyPoints.Add(first);
            m_bDrawing = false;

            // 绘制闭合多边形
            CWnd* pStatic = GetDlgItem(IDC_STATIC);
            CDC* pDC = pStatic->GetDC();
            pDC->SelectStockObject(BLACK_PEN);
            pDC->Polygon(m_PolyPoints.GetData(), m_PolyPoints.GetSize());
            ReleaseDC(pDC);
        }
        else {
            MessageBox(_T("未闭合！请确保首尾点距离小于5像素"), _T("错误"), MB_ICONERROR);
        }
    }
    CDialogEx::OnRButtonDown(nFlags, point);
}

// 填充按钮点击处理
void CCIExp2Dlg::OnBnClickedSeed()
{
    if (m_PolyPoints.GetSize() < 3) {
        MessageBox(_T("请先绘制闭合多边形！"), _T("提示"), MB_ICONINFORMATION);
        return;
    }

    // 计算种子点（多边形包围盒中心）
    CRect rcPoly;
    rcPoly.SetRectEmpty();
    for (int i = 0; i < m_PolyPoints.GetSize(); ++i)
        rcPoly.UnionRect(rcPoly, CRect(m_PolyPoints[i], CSize(1, 1)));

    CPoint seed(rcPoly.CenterPoint());

    // 执行改进的种子填充
    CWnd* pStatic = GetDlgItem(IDC_STATIC);
    CDC* pDC = pStatic->GetDC();
    ImprovedSeedFill(pDC, seed.x, seed.y, RGB(255, 0, 0), RGB(0, 0, 0));
    ReleaseDC(pDC);
}

// 改进的种子填充算法（队列实现）
void CCIExp2Dlg::ImprovedSeedFill(CDC* pDC, int x, int y, COLORREF fillColor, COLORREF edgeColor)
{
    std::queue<CPoint> seedQueue;
    seedQueue.push(CPoint(x, y));

    while (!seedQueue.empty()) {
        CPoint pt = seedQueue.front();
        seedQueue.pop();

        COLORREF currentColor = pDC->GetPixel(pt);
        if (currentColor == fillColor || currentColor == edgeColor)
            continue;

        pDC->SetPixelV(pt.x, pt.y, fillColor);

        // 四邻域扩展
        const int dx[] = { -1, 1, 0, 0 };
        const int dy[] = { 0, 0, -1, 1 };
        for (int i = 0; i < 4; ++i) {
            CPoint newPt(pt.x + dx[i], pt.y + dy[i]);
            if (newPt.x >= 0 && newPt.y >= 0 &&
                newPt.x < m_rcControlArea.Width() &&
                newPt.y < m_rcControlArea.Height())
            {
                COLORREF color = pDC->GetPixel(newPt);
                if (color != fillColor && color != edgeColor) {
                    seedQueue.push(newPt);
                }
            }
        }
    }
}
//判断点是否在多边形内
bool CCIExp2Dlg::IsPointInsidePolygon(const CPoint& pt) const
{
    int nCount = m_PolyPoints.GetSize();
    if (nCount < 3) return false;

    bool bInside = false;
    for (int i = 0, j = nCount - 1; i < nCount; j = i++)
    {
        if (((m_PolyPoints[i].y > pt.y) != (m_PolyPoints[j].y > pt.y)) &&
            (pt.x < (m_PolyPoints[j].x - m_PolyPoints[i].x) * (pt.y - m_PolyPoints[i].y) /
                (m_PolyPoints[j].y - m_PolyPoints[i].y) + m_PolyPoints[i].x))
        {
            bInside = !bInside;
        }
    }
    return bInside;
}

void CCIExp2Dlg::OnBnClickedScanline()
{
    if (m_PolyPoints.GetSize() < 3) {
        MessageBox(_T("请先绘制闭合多边形！"), _T("提示"), MB_ICONINFORMATION);
        return;
    }

    // 计算种子点（多边形包围盒中心）
    CRect rcPoly;
    rcPoly.SetRectEmpty();
    for (int i = 0; i < m_PolyPoints.GetSize(); ++i)
        rcPoly.UnionRect(rcPoly, CRect(m_PolyPoints[i], CSize(1, 1)));

    CPoint seed(rcPoly.CenterPoint());

    // 如果种子点不在多边形内部，则寻找最近的内部点
    if (!IsPointInsidePolygon(seed))
    {
        // 向右扩展寻找内部点（示例逻辑）
        for (int dx = 0; dx < rcPoly.Width(); dx++)
        {
            seed.x += 1;
            if (IsPointInsidePolygon(seed))
                break;
        }
    }

    // 执行扫描线填充（绿色）
    CWnd* pStatic = GetDlgItem(IDC_STATIC);
    CDC* pDC = pStatic->GetDC();
    ScanLineFill(pDC, pStatic, seed.x, seed.y, RGB(0, 255, 0), RGB(0, 0, 0)); // 新增 pStatic 参数
    ReleaseDC(pDC);
}

void CCIExp2Dlg::ScanLineFill(CDC* pDC, CWnd* pStatic, int x, int y, COLORREF fillColor, COLORREF edgeColor)
{
    std::stack<std::pair<int, int>> stack;
    stack.push({ x, y });

    CRect rcClient;
    pStatic->GetClientRect(&rcClient); // 使用传入的 pStatic

    while (!stack.empty())
    {
        int x0 = stack.top().first;
        int y0 = stack.top().second;
        stack.pop();

        // 越界检查
        if (x0 < 0 || x0 >= rcClient.Width() ||
            y0 < 0 || y0 >= rcClient.Height())
            continue;

        // 当前像素已处理过则跳过
        COLORREF currentColor = pDC->GetPixel(x0, y0);
        if (currentColor == fillColor || currentColor == edgeColor)
            continue;

        // 设置当前像素颜色
        pDC->SetPixelV(x0, y0, fillColor);

        // 向右扩展填充
        int xr = x0;
        while (xr + 1 < rcClient.Width() &&
            pDC->GetPixel(xr + 1, y0) != fillColor &&
            pDC->GetPixel(xr + 1, y0) != edgeColor)
        {
            pDC->SetPixelV(++xr, y0, fillColor);
        }

        // 向左扩展填充
        int xl = x0;
        while (xl > 0 &&
            pDC->GetPixel(xl - 1, y0) != fillColor &&
            pDC->GetPixel(xl - 1, y0) != edgeColor)
        {
            pDC->SetPixelV(--xl, y0, fillColor);
        }

        // 处理上一行（y-1）
        for (int x_current = xl; x_current <= xr; x_current++)
        {
            if (y0 - 1 >= 0 &&
                pDC->GetPixel(x_current, y0 - 1) != fillColor &&
                pDC->GetPixel(x_current, y0 - 1) != edgeColor)
            {
                stack.push({ x_current, y0 - 1 });
            }
        }

        // 处理下一行（y+1）
        for (int x_current = xl; x_current <= xr; x_current++)
        {
            if (y0 + 1 < rcClient.Height() &&
                pDC->GetPixel(x_current, y0 + 1) != fillColor &&
                pDC->GetPixel(x_current, y0 + 1) != edgeColor)
            {
                stack.push({ x_current, y0 + 1 });
            }
        }
    }
}
