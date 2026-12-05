package xyz.mlxkj.tlias.fliter;

import xyz.mlxkj.tlias.utils.JwtUtils;
import jakarta.servlet.*;
import jakarta.servlet.annotation.WebFilter;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

import java.io.IOException;

@WebFilter(urlPatterns = "/*")//所有资源都拦截
public class TokenFilter implements Filter {
    //来个日志对象
    private static final org.slf4j.Logger log = org.slf4j.LoggerFactory.getLogger(TokenFilter.class);
    /**
     * 登录拦截 ---实现过滤方法
     * @param servletRequest  请求对象
     * @param servletResponse  响应对象
     * @param filterChain    过滤器链---保安
     * @throws IOException
     * @throws ServletException
     */
    @Override
    public void doFilter(ServletRequest servletRequest, ServletResponse servletResponse, FilterChain filterChain) throws IOException, ServletException {
        //请求对象 响应对象 向下转型 符合http协议的
        HttpServletRequest request = (HttpServletRequest) servletRequest;
        HttpServletResponse response = (HttpServletResponse) servletResponse;
        //1:获取请求路径
        String url = request.getRequestURL().toString();//长路径 http://localhost:8080/tlias/depts
        //2: 判断是否包含login
        if(url.contains("login")){//登录请求
            log.info("登录请求，放行");
            filterChain.doFilter(request,response);//放行
            return;
        }
        //3: 获取请求头令牌
        String jwt = request.getHeader("token");
        //4：判断令牌 不存在
        if(jwt == null){//是空的 没有令牌
            log.info("请求头令牌为空");
            response.setStatus(401);
            return;
        }
        //5: 存在就校验
        try{
            JwtUtils.parseJWT(jwt);
        }catch (Exception ex){
            ex.printStackTrace();
            log.info("令牌校验失败");
            response.setStatus(401);
            return;
        }
        //6放行
        log.info("令牌校验通过");
        filterChain.doFilter(request,response);

    }
}