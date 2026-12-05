
// CIExp4Dlg.cpp: 实现文件
//

#include "pch.h"
#include "framework.h"
#include "CIExp4.h"
#include "CIExp4Dlg.h"
#include "afxdialogex.h"

#ifdef _DEBUG
#define new DEBUG_NEW
#endif


// 用于应用程序“关于”菜单项的 CAboutDlg 对话框

class CAboutDlg : public CDialogEx
{
public:
	CAboutDlg();

// 对话框数据
#ifdef AFX_DESIGN_TIME
	enum { IDD = IDD_ABOUTBOX };
#endif

	protected:
	virtual void DoDataExchange(CDataExchange* pDX);    // DDX/DDV 支持

// 实现
protected:
	DECLARE_MESSAGE_MAP()
};

CAboutDlg::CAboutDlg() : CDialogEx(IDD_ABOUTBOX)
{
}

void CAboutDlg::DoDataExchange(CDataExchange* pDX)
{
	CDialogEx::DoDataExchange(pDX);
}

BEGIN_MESSAGE_MAP(CAboutDlg, CDialogEx)
END_MESSAGE_MAP()


// CCIExp4Dlg 对话框



CCIExp4Dlg::CCIExp4Dlg(CWnd* pParent /*=nullptr*/)
	: CDialogEx(IDD_CIEXP4_DIALOG, pParent)
{
	m_hIcon = AfxGetApp()->LoadIcon(IDR_MAINFRAME);
}

void CCIExp4Dlg::DoDataExchange(CDataExchange* pDX)
{
	CDialogEx::DoDataExchange(pDX);
}

BEGIN_MESSAGE_MAP(CCIExp4Dlg, CDialogEx)
	ON_WM_SYSCOMMAND()
	ON_WM_PAINT()
	ON_WM_QUERYDRAGICON()
	ON_BN_CLICKED(IDC_BUTTON1, &CCIExp4Dlg::OnBnClickedButton1)
	ON_BN_CLICKED(IDC_BUTTON2, &CCIExp4Dlg::OnBnClickedButton2)
	
END_MESSAGE_MAP()


// CCIExp4Dlg 消息处理程序

BOOL CCIExp4Dlg::OnInitDialog()
{
	CDialogEx::OnInitDialog();

	// 将“关于...”菜单项添加到系统菜单中。

	// IDM_ABOUTBOX 必须在系统命令范围内。
	ASSERT((IDM_ABOUTBOX & 0xFFF0) == IDM_ABOUTBOX);
	ASSERT(IDM_ABOUTBOX < 0xF000);

	CMenu* pSysMenu = GetSystemMenu(FALSE);
	if (pSysMenu != nullptr)
	{
		BOOL bNameValid;
		CString strAboutMenu;
		bNameValid = strAboutMenu.LoadString(IDS_ABOUTBOX);
		ASSERT(bNameValid);
		if (!strAboutMenu.IsEmpty())
		{
			pSysMenu->AppendMenu(MF_SEPARATOR);
			pSysMenu->AppendMenu(MF_STRING, IDM_ABOUTBOX, strAboutMenu);
		}
	}

	// 设置此对话框的图标。  当应用程序主窗口不是对话框时，框架将自动
	//  执行此操作
	SetIcon(m_hIcon, TRUE);			// 设置大图标
	SetIcon(m_hIcon, FALSE);		// 设置小图标

	// TODO: 在此添加额外的初始化代码

	return TRUE;  // 除非将焦点设置到控件，否则返回 TRUE
}

void CCIExp4Dlg::OnSysCommand(UINT nID, LPARAM lParam)
{
	if ((nID & 0xFFF0) == IDM_ABOUTBOX)
	{
		CAboutDlg dlgAbout;
		dlgAbout.DoModal();
	}
	else
	{
		CDialogEx::OnSysCommand(nID, lParam);
	}
}

// 如果向对话框添加最小化按钮，则需要下面的代码
//  来绘制该图标。  对于使用文档/视图模型的 MFC 应用程序，
//  这将由框架自动完成。


//当用户拖动最小化窗口时系统调用此函数取得光标
//显示。
HCURSOR CCIExp4Dlg::OnQueryDragIcon()
{
	return static_cast<HCURSOR>(m_hIcon);
}


// 计算区域编码
int CCIExp4Dlg::ComputeOutCode(CPoint point) {
    int code = 0;
    if (point.x < m_clipRect.left) code |= 0x01;      // 左
    else if (point.x > m_clipRect.right) code |= 0x02; // 右
    if (point.y < m_clipRect.top) code |= 0x04;       // 上
    else if (point.y > m_clipRect.bottom) code |= 0x08; // 下
    return code;
}

// Cohen-Sutherland线段裁剪算法
BOOL CCIExp4Dlg::CohenSutherlandClip(CPoint& p1, CPoint& p2) {
    int outcode1 = ComputeOutCode(p1);
    int outcode2 = ComputeOutCode(p2);

    while (TRUE) {
        if (!(outcode1 | outcode2)) return TRUE; // 完全在内部
        if (outcode1 & outcode2) return FALSE;   // 完全在外部

        int outcodeOut = outcode1 ? outcode1 : outcode2;
        CPoint point;

        // 计算交点
        if (outcodeOut & 0x08) { // 下边
            point.x = p1.x + (p2.x - p1.x) * (m_clipRect.bottom - p1.y) / (p2.y - p1.y);
            point.y = m_clipRect.bottom;
        }
        else if (outcodeOut & 0x04) { // 上边
            point.x = p1.x + (p2.x - p1.x) * (m_clipRect.top - p1.y) / (p2.y - p1.y);
            point.y = m_clipRect.top;
        }
        else if (outcodeOut & 0x02) { // 右边
            point.y = p1.y + (p2.y - p1.y) * (m_clipRect.right - p1.x) / (p2.x - p1.x);
            point.x = m_clipRect.right;
        }
        else if (outcodeOut & 0x01) { // 左边
            point.y = p1.y + (p2.y - p1.y) * (m_clipRect.left - p1.x) / (p2.x - p1.x);
            point.x = m_clipRect.left;
        }

        // 更新外部点
        if (outcodeOut == outcode1) {
            p1 = point;
            outcode1 = ComputeOutCode(p1);
        }
        else {
            p2 = point;
            outcode2 = ComputeOutCode(p2);
        }
    }
}

// Sutherland-Hodgman多边形裁剪
void CCIExp4Dlg::SutherlandHodgmanClip() {
    CArray<CPoint> input, output;
    input.Copy(m_polygon);

    // 按顺序处理四条裁剪边（上、右、下、左）
    CPoint edges[4][2] = {
        { {m_clipRect.left, m_clipRect.top}, {m_clipRect.right, m_clipRect.top} },    // 上边
        { {m_clipRect.right, m_clipRect.top}, {m_clipRect.right, m_clipRect.bottom} }, // 右边
        { {m_clipRect.right, m_clipRect.bottom}, {m_clipRect.left, m_clipRect.bottom} },  // 下边
        { {m_clipRect.left, m_clipRect.bottom}, {m_clipRect.left, m_clipRect.top} }      // 左边
    };

    for (int i = 0; i < 4; i++) {
        ClipAgainstEdge(edges[i][0], edges[i][1], input, output);
        input.RemoveAll();
        input.Copy(output);
        output.RemoveAll();
        if (input.GetSize() < 3) break; // 无法构成多边形
    }

    m_clippedPolygon.RemoveAll();
    m_clippedPolygon.Copy(input);
}

// 对单条边进行裁剪
void CCIExp4Dlg::ClipAgainstEdge(CPoint edgeStart, CPoint edgeEnd, CArray<CPoint>& input, CArray<CPoint>& output) {
    output.RemoveAll();
    if (input.IsEmpty()) return;

    CPoint S = input[input.GetSize() - 1]; // 前一个点
    for (INT_PTR i = 0; i < input.GetSize(); i++) {
        CPoint P = input[i];
        if (Inside(P, edgeStart, edgeEnd)) {
            if (!Inside(S, edgeStart, edgeEnd)) {
                output.Add(ComputeIntersection(S, P, edgeStart, edgeEnd));
            }
            output.Add(P);
        }
        else if (Inside(S, edgeStart, edgeEnd)) {
            output.Add(ComputeIntersection(S, P, edgeStart, edgeEnd));
        }
        S = P; // 移动到下一个点
    }
}

// 判断点是否在裁剪边内侧
int CCIExp4Dlg::Inside(CPoint point, CPoint edgeStart, CPoint edgeEnd) {
    if (edgeStart.y == edgeEnd.y) { // 水平边
        if (edgeStart.x < edgeEnd.x) // 上边，内侧为下方
            return (point.y >= edgeStart.y) ? 1 : 0;
        else // 下边，内侧为上方
            return (point.y <= edgeStart.y) ? 1 : 0;
    }
    else { // 垂直边
        if (edgeStart.y < edgeEnd.y) // 右边，内侧为左侧
            return (point.x <= edgeStart.x) ? 1 : 0;
        else // 左边，内侧为右侧
            return (point.x >= edgeStart.x) ? 1 : 0;
    }
}

// 计算线段交点
CPoint CCIExp4Dlg::ComputeIntersection(CPoint start, CPoint end, CPoint edgeStart, CPoint edgeEnd) {
    CPoint intersect;

    // 线段参数方程求交
    double x1 = start.x, y1 = start.y;
    double x2 = end.x, y2 = end.y;
    double x3 = edgeStart.x, y3 = edgeStart.y;
    double x4 = edgeEnd.x, y4 = edgeEnd.y;

    double denom = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4);
    if (denom == 0) return start; // 平行，返回任意点

    double t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / denom;
    intersect.x = x1 + t * (x2 - x1);
    intersect.y = y1 + t * (y2 - y1);

    return intersect;
}

// 按钮1：生成随机线段并裁剪
void CCIExp4Dlg::OnBnClickedButton1() {
    CRect rect;
    GetClientRect(&rect);
    m_lineStart.x = rand() % rect.Width();
    m_lineStart.y = rand() % rect.Height();
    m_lineEnd.x = rand() % rect.Width();
    m_lineEnd.y = rand() % rect.Height();

    // 设置裁剪窗口（示例位置，可调整）
    m_clipRect = CRect(100, 100, 400, 400);

    // 裁剪线段
    CPoint p1 = m_lineStart, p2 = m_lineEnd;
    BOOL bVisible = CohenSutherlandClip(p1, p2);
    if (bVisible) {
        m_clippedLineStart = p1;
        m_clippedLineEnd = p2;
    }
    else {
        m_clippedLineStart = m_clippedLineEnd = CPoint(-1, -1); // 标记不可见
    }

    Invalidate();
}

void CCIExp4Dlg::OnBnClickedButton2() {
    m_polygon.RemoveAll();
    CRect rect;
    GetClientRect(&rect); // 获取对话框客户区范围

    // 生成3到5个顶点（边数不超过5）
    int nPoints = 3 + (rand() % 3); // 3、4、5个顶点
    for (int i = 0; i < nPoints; ++i) {
        CPoint pt(
            rect.left + rand() % rect.Width(),
            rect.top + rand() % rect.Height()
        );
        m_polygon.Add(pt);
    }

    // 设置裁剪窗口为固定大小（与按钮1相同）
    m_clipRect = CRect(100, 100, 400, 400); // 与按钮1的裁剪区域一致
    SutherlandHodgmanClip(); // 执行裁剪算法
    Invalidate(); // 刷新界面
}

// 在OnPaint中绘制图形
void CCIExp4Dlg::OnPaint() {
    CPaintDC dc(this);

    // 绘制裁剪窗口（虚线）
    CPen dashPen(PS_DASH, 1, RGB(0, 0, 0));
    dc.SelectObject(&dashPen);
    dc.SelectStockObject(NULL_BRUSH);
    dc.Rectangle(m_clipRect);

    // 绘制原始线段（红色）
    if (m_lineStart != CPoint(0, 0) && m_lineEnd != CPoint(0, 0)) {
        CPen redPen(PS_SOLID, 2, RGB(255, 0, 0));
        dc.SelectObject(&redPen);
        dc.MoveTo(m_lineStart);
        dc.LineTo(m_lineEnd);
    }

    // 绘制裁剪后的线段（绿色）
    if (m_clippedLineStart != m_clippedLineEnd) {
        CPen greenPen(PS_SOLID, 2, RGB(0, 255, 0));
        dc.SelectObject(&greenPen);
        dc.MoveTo(m_clippedLineStart);
        dc.LineTo(m_clippedLineEnd);
    }

    // 绘制原始多边形（蓝色）
    if (m_polygon.GetSize() >= 3) {
        CPen bluePen(PS_SOLID, 2, RGB(0, 0, 255));
        dc.SelectObject(&bluePen);
        dc.Polyline(m_polygon.GetData(), m_polygon.GetSize());
        dc.LineTo(m_polygon[0]); // 闭合
    }

    // 绘制裁剪后的多边形（绿色）
    if (m_clippedPolygon.GetSize() >= 3) {
        CPen greenPen(PS_SOLID, 2, RGB(0, 255, 0));
        dc.SelectObject(&greenPen);
        dc.Polyline(m_clippedPolygon.GetData(), m_clippedPolygon.GetSize());
        dc.LineTo(m_clippedPolygon[0]); // 闭合
    }

    // 恢复默认画笔
    dc.SelectStockObject(BLACK_PEN);
}
