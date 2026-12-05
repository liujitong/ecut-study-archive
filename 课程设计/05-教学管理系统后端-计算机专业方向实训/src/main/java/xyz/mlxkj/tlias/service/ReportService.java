package xyz.mlxkj.tlias.service;

import xyz.mlxkj.tlias.pojo.ClazzOption;
import xyz.mlxkj.tlias.pojo.JobOption;

import java.util.List;
import java.util.Map;

public interface ReportService {
    /**
     * 统计各个职位的员工人数
     * @return
     */
    JobOption getEmpJobData();

    List<Map> getEmpGenderData();

    List<Map> getStudentDegreeData();

    ClazzOption getStudentCountData();
}