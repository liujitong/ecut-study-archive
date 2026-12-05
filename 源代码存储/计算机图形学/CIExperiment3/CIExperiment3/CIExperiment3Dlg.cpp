
// CIExperiment3Dlg.cpp: 实现文件
//

#include "pch.h"
#include "framework.h"
#include "CIExperiment3.h"
#include "CIExperiment3Dlg.h"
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


// CCIExperiment3Dlg 对话框



CCIExperiment3Dlg::CCIExperiment3Dlg(CWnd* pParent /*=nullptr*/)
	: CDialogEx(IDD_CIEXPERIMENT3_DIALOG, pParent)
{
	m_hIcon = AfxGetApp()->LoadIcon(IDR_MAINFRAME);
}

void CCIExperiment3Dlg::DoDataExchange(CDataExchange* pDX)
{
	CDialogEx::DoDataExchange(pDX);
}

BEGIN_MESSAGE_MAP(CCIExperiment3Dlg, CDialogEx)
	ON_WM_SYSCOMMAND()
	ON_WM_PAINT()
	ON_WM_QUERYDRAGICON()
	ON_BN_CLICKED(IDC_DrawRectangle, &CCIExperiment3Dlg::OnBnClickedDrawrectangle)
	ON_BN_CLICKED(IDC_DrawRectangle2, &CCIExperiment3Dlg::OnBnClickedDrawrectangle2)
	ON_BN_CLICKED(IDC_DrawRectangle3, &CCIExperiment3Dlg::OnBnClickedDrawrectangle3)
END_MESSAGE_MAP()


// CCIExperiment3Dlg 消息处理程序

BOOL CCIExperiment3Dlg::OnInitDialog()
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

void CCIExperiment3Dlg::OnSysCommand(UINT nID, LPARAM lParam)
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

void CCIExperiment3Dlg::OnPaint()
{
	if (IsIconic())
	{
		CPaintDC dc(this); // 用于绘制的设备上下文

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

//当用户拖动最小化窗口时系统调用此函数取得光标
//显示。
HCURSOR CCIExperiment3Dlg::OnQueryDragIcon()
{
	return static_cast<HCURSOR>(m_hIcon);
}


// 正轴测投影函数
static void Polyhedral(CDC* pDC, int x[], int y[], int z[], int pn, int PLine[],
	int edgeCount, float cx, float cy, int dx, int dy, COLORREF color)
{
	int xx[50], yy[50];

	// 应用旋转和平移变换
	for (int i = 0; i < pn; i++)
	{
		xx[i] = static_cast<int>(x[i] * cos(cy) + z[i] * sin(cy) + dx);
		yy[i] = static_cast<int>(x[i] * sin(cy) * sin(cx) +
			y[i] * cos(cx) -
			z[i] * cos(cy) * sin(cx) + dy);
	}

	// 绘制所有边
	for (int j = 0; j < edgeCount; j++)
	{
		int v1 = PLine[2 * j];
		int v2 = PLine[2 * j + 1];
		pDC->MoveTo(xx[v1], yy[v1]);
		pDC->LineTo(xx[v2], yy[v2]);
	}
}

void CCIExperiment3Dlg::OnBnClickedDrawrectangle()
{
	// 获取静态控件的设备上下文
	CStatic* pStatic = (CStatic*)GetDlgItem(IDC_STATIC);
	CDC* pDC = pStatic->GetDC();

	// 长方体顶点坐标（8个顶点）
	int x[] = { 0, 100, 100, 0, 0, 100, 100, 0 };
	int y[] = { 0, 0, 100, 100, 0, 0, 100, 100 };
	int z[] = { 0, 0, 0, 0, 200, 200, 200, 200 };
	int pn = 8;

	// 边数组（每条边由两个顶点索引组成）
	int pl[] = {
		0,1, 1,2, 2,3, 3,0,  // 底面
		4,5, 5,6, 6,7, 7,4,  // 顶面
		0,4, 1,5, 2,6, 3,7   // 侧边
	};
	int edgeCount = sizeof(pl) / sizeof(pl[0]) / 2;

	// 设置旋转角度和位移
	float cx = 45 * 3.1415926 / 180.0; // 绕X轴旋转45度
	float cy = 5 * 3.1415926 / 180.0;  // 绕Y轴旋转5度
	int dx = 100, dy = 300;            // 平移量
	COLORREF color = RGB(0, 0, 0);     // 线框颜色为黑色

	// 调用正轴测投影函数
	Polyhedral(pDC, x, y, z, pn, pl, edgeCount, cx, cy, dx, dy, color);

	// 释放设备上下文
	pStatic->ReleaseDC(pDC);
}

// 斜平行投影函数实现
static void Polyhedra2(CDC* pDC, int x[], int y[], int z[], int pn, int PLine[],
	int edgeCount, int xp, int yp, int zp, int dx, int dy, COLORREF color)
{
	int xx[50], yy[50];

	// 斜投影变换公式：
	// 将3D点投影到投影面（假设投影面为z=0）
	// 投影方向向量为 (xp, yp, zp)
	// 公式推导：
	//   x' = x - (xp/zp)*z + dx
	//   y' = y - (yp/zp)*z + dy
	// 这样沿着投影方向将z轴坐标的影响投射到x和y方向
	for (int i = 0; i < pn; i++)
	{
		float zFactor = (float)z[i] / zp; // 计算z方向的缩放因子
		xx[i] = static_cast<int>(x[i] - xp * zFactor + dx);
		yy[i] = static_cast<int>(y[i] - yp * zFactor + dy);
	}

	// 绘制所有边
	for (int j = 0; j < edgeCount; j++)
	{
		int v1 = PLine[2 * j];
		int v2 = PLine[2 * j + 1];
		pDC->MoveTo(xx[v1], yy[v1]);
		pDC->LineTo(xx[v2], yy[v2]);
	}
}

void CCIExperiment3Dlg::OnBnClickedDrawrectangle2()
{
	// 获取静态控件的设备上下文
	CStatic* pStatic = (CStatic*)GetDlgItem(IDC_STATIC);
	CDC* pDC = pStatic->GetDC();

	// 长方体顶点坐标（8个顶点）
	int x[] = { 0, 100, 100, 0, 0, 100, 100, 0 };
	int y[] = { 0, 0, 100, 100, 0, 0, 100, 100 };
	int z[] = { 0, 0, 0, 0, 200, 200, 200, 200 };
	int pn = 8;

	// 边数组（每条边由两个顶点索引组成）
	int pl[] = {
		0,1, 1,2, 2,3, 3,0,  // 底面
		4,5, 5,6, 6,7, 7,4,  // 顶面
		0,4, 1,5, 2,6, 3,7   // 侧边
	};
	int edgeCount = sizeof(pl) / sizeof(pl[0]) / 2;

	// 设置投影方向向量（xp, yp, zp）= (1, 1, 2)
	// 说明：
	// - 选择z轴方向分量大于x/y分量，确保投影方向向z轴正方向倾斜
	// - 保证投影方向向量不与投影面垂直（假设投影面为z=0）
	int xp = 1, yp = 1, zp = 3;

	// 设置位移量和颜色
	int dx = 100, dy = 300;
	COLORREF color = RGB(0, 0, 0);

	// 调用斜平行投影函数
	Polyhedra2(pDC, x, y, z, pn, pl, edgeCount, xp, yp, zp, dx, dy, color);

	// 释放设备上下文
	pStatic->ReleaseDC(pDC);
}

// 三点透视投影函数实现
static void Polyhedra3(CDC* pDC, int x[], int y[], int z[], int pn, int PLine[],
	int edgeCount, int h, float a, float b, int ddx, int ddy, int ddz,
	int dx, int dy, COLORREF color)
{
	int xx[50], yy[50];

	// 透视投影变换公式推导：
	// 1. 应用旋转和平移（透视前）
	// 2. 计算透视因子H = 1 + (变换后的z坐标)/h
	// 3. 将坐标投影到视平面并缩放
	for (int i = 0; i < pn; i++)
	{
		// 旋转和平移（透视前）
		float x_rot = x[i] * cos(b) + z[i] * sin(b) + ddx;
		float y_rot = y[i] * cos(a) +
			(x[i] * sin(b) * sin(a) - z[i] * cos(b) * sin(a)) + ddy;
		float z_rot = -x[i] * sin(b) + z[i] * cos(b) + ddz;

		// 计算透视因子H
		float H = 1.0f + (z_rot) / (float)h;

		// 投影到视平面并缩放
		xx[i] = static_cast<int>((x_rot) / H + dx);
		yy[i] = static_cast<int>((y_rot) / H + dy);
	}

	// 绘制所有边
	for (int j = 0; j < edgeCount; j++)
	{
		int v1 = PLine[2 * j];
		int v2 = PLine[2 * j + 1];
		pDC->MoveTo(xx[v1], yy[v1]);
		pDC->LineTo(xx[v2], yy[v2]);
	}
}

void CCIExperiment3Dlg::OnBnClickedDrawrectangle3()
{
	// 获取静态控件的设备上下文
	CStatic* pStatic = (CStatic*)GetDlgItem(IDC_STATIC);
	CDC* pDC = pStatic->GetDC();

	// 长方体顶点坐标（8个顶点）
	int x[] = { 0, 100, 100, 0, 0, 100, 100, 0 };
	int y[] = { 0, 0, 100, 100, 0, 0, 100, 100 };
	int z[] = { 0, 0, 0, 0, 200, 200, 200, 200 };
	int pn = 8;

	// 边数组（每条边由两个顶点索引组成）
	int pl[] = {
		0,1, 1,2, 2,3, 3,0,  // 底面
		4,5, 5,6, 6,7, 7,4,  // 顶面
		0,4, 1,5, 2,6, 3,7   // 侧边
	};
	int edgeCount = sizeof(pl) / sizeof(pl[0]) / 2;

	// 设置透视参数
	int h = 1000;            // 视点到视平面的距离（越大越接近平行投影）
	float a = 0.0f;          // 绕X轴旋转角度（弧度，0度表示不旋转）
	float b = 0.0f;          // 绕Y轴旋转角度（弧度，0度实现一点透视）

	// 透视前的平移量（调整物体位置）
	int ddx = 0, ddy = 0, ddz = 0;

	// 屏幕显示平移量（调整图形在窗口中的位置）
	int dx = 100, dy = 300;
	COLORREF color = RGB(0, 0, 0);

	// 调用三点透视函数（设置b=0实现一点透视）
	Polyhedra3(pDC, x, y, z, pn, pl, edgeCount, h, a, b, ddx, ddy, ddz, dx, dy, color);

	// 释放设备上下文
	pStatic->ReleaseDC(pDC);
}
