
// CIExp4Dlg.h: 头文件
//

#pragma once


// CCIExp4Dlg 对话框
class CCIExp4Dlg : public CDialogEx
{
// 构造
public:
	CCIExp4Dlg(CWnd* pParent = nullptr);	// 标准构造函数

// 对话框数据
#ifdef AFX_DESIGN_TIME
	enum { IDD = IDD_CIEXP4_DIALOG };
#endif

	protected:
	virtual void DoDataExchange(CDataExchange* pDX);	// DDX/DDV 支持

private:
	CRect m_clipRect; // 裁剪窗口
	CPoint m_lineStart, m_lineEnd; // 原始线段端点
	CPoint m_clippedLineStart, m_clippedLineEnd; // 裁剪后线段端点
	CArray<CPoint> m_polygon; // 原始多边形顶点
	CArray<CPoint> m_clippedPolygon; // 裁剪后多边形顶点

	int ComputeOutCode(CPoint point);
	BOOL CohenSutherlandClip(CPoint& p1, CPoint& p2);
	// ...

// 实现
protected:
	HICON m_hIcon;

	// 生成的消息映射函数
	virtual BOOL OnInitDialog();
	afx_msg void OnSysCommand(UINT nID, LPARAM lParam);
	afx_msg void OnPaint();
	void SutherlandHodgmanClip();
	void ClipAgainstEdge(CPoint edgeStart, CPoint edgeEnd, CArray<CPoint>& input, CArray<CPoint>& output);
	int Inside(CPoint point, CPoint edgeStart, CPoint edgeEnd);
	CPoint ComputeIntersection(CPoint start, CPoint end, CPoint edgeStart, CPoint edgeEnd);
	afx_msg HCURSOR OnQueryDragIcon();
	DECLARE_MESSAGE_MAP()
public:
	afx_msg void OnBnClickedButton1();
	afx_msg void OnBnClickedButton2();
};


