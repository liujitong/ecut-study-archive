package xyz.mlxkj.tlias.controller;

import xyz.mlxkj.tlias.pojo.ClazzOption;
import xyz.mlxkj.tlias.pojo.JobOption;
import xyz.mlxkj.tlias.pojo.Result;
import xyz.mlxkj.tlias.service.ReportService;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;
import java.util.Map;

@RequestMapping("/report")
@RestController
public class ReportController {
    //请帮我生成一个 日志对象
    private static final Logger log = LoggerFactory.getLogger(ReportController.class);

    @Autowired
    private ReportService reportService;

    /**
     * 统计各个职位的员工人数
     */
    @GetMapping("/empJobData")
    public Result getEmpJobData(){
        log.info("统计各个职位的员工人数");
        JobOption jobOption = reportService.getEmpJobData();
        return Result.success(jobOption);
    }
    /**
     * 统计各个性别的员工人数
     */
    @GetMapping("empGenderData")
    public Result getEmpGenderData(){
        log.info("统计各个性别的员工人数");
        List<Map> genderList = reportService.getEmpGenderData();
        return Result.success(genderList);
    }
    /**
     * 统计各个学历的学生人数
     */
    @GetMapping("/studentDegreeData")
    public Result getStudentDegreeData()
        {
            log.info("统计各个学历的学生人数");
            List<Map> degreeList = reportService.getStudentDegreeData();
            return Result.success(degreeList);
        }
    /**
     * 班级人数统计
     */
    @GetMapping("/studentCountData")
    public Result getStudentCountData()
    {
        log.info("班级人数统计");
        return Result.success(reportService.getStudentCountData());
    }
}