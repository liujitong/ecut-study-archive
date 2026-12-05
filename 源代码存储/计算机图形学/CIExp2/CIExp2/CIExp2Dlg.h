#pragma once
#include "afxwin.h"
#include <queue>

// CCIExp2Dlg 对话框
class CCIExp2Dlg : public CDialogEx
{
public:
    CCIExp2Dlg(CWnd* pParent = nullptr);  // 标准构造函数

protected:
    virtual void DoDataExchange(CDataExchange* pDX);  // DDX/DDV 支持

protected:
    HICON m_hIcon;

    // 消息映射函数
    virtual BOOL OnInitDialog();
    afx_msg void OnSysCommand(UINT nID, LPARAM lParam);
    afx_msg void OnPaint();
    afx_msg HCURSOR OnQueryDragIcon();
    afx_msg void OnBnClickedSeed();
    afx_msg void OnLButtonDown(UINT nFlags, CPoint point);
    afx_msg void OnRButtonDown(UINT nFlags, CPoint point);

    DECLARE_MESSAGE_MAP()

private:
    void ImprovedSeedFill(CDC* pDC, int x, int y, COLORREF fillColor, COLORREF edgeColor);

public:
    CArray<CPoint, CPoint> m_PolyPoints;  // 存储多边形顶点
    bool m_bDrawing;                      // 绘制状态标志
    CPoint m_ptControlOrigin;             // 控件左上角屏幕坐标
    CRect m_rcControlArea;                // 控件客户区矩形
    afx_msg void OnBnClickedScanline();
    bool IsPointInsidePolygon(const CPoint& pt) const;
    void  ScanLineFill(CDC* pDC, CWnd* pStatic, int x, int y, COLORREF fillColor, COLORREF edgeColor);

    // 新增消息映射
    afx_msg void OnBnClickedBrowsePattern();
    afx_msg void OnBnClickedPatternFill();
    CBitmap m_bmpPattern; // 存储位图
    bool m_bPatternSelected = false;
};