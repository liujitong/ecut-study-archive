package xyz.mlxkj.tlias.mapper;

import com.github.pagehelper.Page;
import org.apache.ibatis.annotations.*;
import xyz.mlxkj.tlias.pojo.Emp;
import xyz.mlxkj.tlias.pojo.EmpQueryParam;

import java.util.List;
import java.util.Map;

@Mapper
public interface EmpMapper {

    List<Emp> list(EmpQueryParam empQueryParam);

    /**
     * 新增员工数据
     * 这里需要进行主键返回的配置
     */
    @Options(useGeneratedKeys = true, keyProperty = "id")
    @Insert("insert into emp(username, name, gender, phone, job, salary, image, entry_date, dept_id, create_time, update_time) " +
            "values (#{username},#{name},#{gender},#{phone},#{job},#{salary},#{image},#{entryDate},#{deptId},#{createTime},#{updateTime})")
    void insert(Emp emp);
    /**
     * 批量删除员工信息
     */
    void deleteByIds(List<Integer> ids);

    /*
     根据员工id 查询员工基本信息
    */
    @Select("select * from emp where id=#{id}")
    Emp getById(Integer id);

    void updateById(Emp emp);
    /**
     * 统计各个职位的员工人数
     */
    @MapKey("pos")
    List<Map<String,Object>> countEmpJobData();

    /**
     * 统计员工性别信息
     */
    @MapKey("name")
    List<Map> countEmpGenderData();

    @Select("select count(*) from emp where dept_id=#{id}")
    int countEmpByDeptId(Integer id);


    /**
     * 根据用户名和密码查询员工信息
     */
    @Select("select * from emp where username = #{username} and password = #{password}")
    Emp getUsernameAndPassword(Emp emp);
}