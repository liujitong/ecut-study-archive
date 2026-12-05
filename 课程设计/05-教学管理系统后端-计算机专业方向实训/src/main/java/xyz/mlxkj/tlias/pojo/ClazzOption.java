package xyz.mlxkj.tlias.pojo;

import java.util.List;

public class ClazzOption {
    private List clazzList;
    private List dataList;

    public List getClazzList() {
        return clazzList;
    }

    public void setClazzList(List clazzList) {
        this.clazzList = clazzList;
    }

    public List getDataList() {
        return dataList;
    }

    public void setDataList(List dataList) {
        this.dataList = dataList;
    }

    @Override
    public String toString() {
        return "ClazzOption{" +
                "clazzList=" + clazzList +
                ", dataList=" + dataList +
                '}';
    }

    public ClazzOption(List clazzList, List dataList) {
        this.clazzList = clazzList;
        this.dataList = dataList;
    }
}
