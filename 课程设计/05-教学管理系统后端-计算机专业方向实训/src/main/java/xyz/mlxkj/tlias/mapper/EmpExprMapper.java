package xyz.mlxkj.tlias.mapper;

import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Select;
import xyz.mlxkj.tlias.pojo.EmpExpr;

import java.util.List;

@Mapper
public interface EmpExprMapper {

    /**
     * 批量插入员工数据
     * @param exprList 员工数据集合
     *
     */
    void insertBatch(List<EmpExpr> exprList);
    /**
     * 根据员工的ID批量删除工作经历信息
     */
    void deleteByEmpIds(List<Integer> empIds);

    /**
     * 根据员工ID查询工作经历信息
     * @param empId 员工ID
     * @return 工作经历列表
     */
    @Select("select * from emp_expr where emp_id = #{empId}")
    List<EmpExpr> getByEmpId(Integer empId);
}