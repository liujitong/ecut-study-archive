package xyz.mlxkj.tlias.mapper;

import org.apache.ibatis.annotations.Delete;
import org.apache.ibatis.annotations.Insert;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Select;
import xyz.mlxkj.tlias.pojo.Clazz;
import xyz.mlxkj.tlias.pojo.ClazzQueryParam;

import java.util.List;

@Mapper
public interface ClazzMapper {

    List<Clazz> list(ClazzQueryParam clazzQueryParam);

    @Insert("insert into clazz(name, begin_date, end_date, create_time, update_time, room, master_id,subject) " +
            "values (#{name}, #{beginDate}, #{endDate}, #{createTime}, #{updateTime}, #{room}, #{masterId}, #{subject})")
    void insert(Clazz clazz);

    //根据id查询信息
    @Select("select * from clazz where id = #{id}")
    Clazz selectById(Integer id);

    void update(Clazz clazz);

    @Delete("delete from clazz where id = #{id}")
    void delete(Integer id);
}
